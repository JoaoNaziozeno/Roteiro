# -*- coding: utf-8 -*-
"""
Treino · IA, Fase 6 (produção e carreira), parte 2: de "Linux e shell avançado" a "Certificações".

Questões de marcar para fixar cada aula (formato em treino_js.py). Toda questão de código é conferida rodando
o Python de verdade (python -X utf8 treino.py): o gabarito é o que o programa mostra na tela.
Shell, GitHub Actions, Kubernetes, filas, Redis, Gradio e o navegador aparecem em "versões de brinquedo" que
imitam a ideia em Python puro, e nas questões de conceito, com o código (bash, YAML, JavaScript) à mostra.
"""
import textwrap


def c(s):
    """Código: tira a quebra de linha do começo e a indentação comum."""
    return textwrap.dedent(s).strip("\n")


# Aulas de carreira: o treino é quase todo de situação (conceito), com um pouco de código para conferir.
SEM_CODIGO = {
    "Currículo e entrevistas técnicas",
    "Contribuir com open source",
    "Escrever artigos e posts",
    "Comunidades e eventos",
    "Certificações (opcional)",
}

TREINO = {
    # ------------------------------------------------------------------ Linux
    "Linux e shell avançado": [
        {"k": "saida", "pergunta": "O mesmo que <code>grep ERROR app.log | cut -d' ' -f4 | sort | uniq -c | sort -rn</code>, feito em Python. O que aparece?",
         "codigo": c('''
            from collections import Counter
            log = """2026-03-01 10:00 ERROR api timeout
            2026-03-01 10:01 INFO api ok
            2026-03-01 10:02 ERROR banco conexão
            2026-03-01 10:03 ERROR api timeout"""
            erros = [l for l in log.splitlines() if "ERROR" in l]          # grep ERROR
            servicos = [l.split()[3] for l in erros]                        # cut -d' ' -f4
            print(Counter(sorted(servicos)).most_common())                  # sort | uniq -c | sort -rn
         '''),
         "opcoes": ["[('api', 2), ('banco', 1)]", "[('banco', 1), ('api', 2)]", "[('api', 3), ('banco', 1)]", "[('ERROR', 3)]"],
         "correta": 0,
         "porques": ["", "<code>most_common</code> ordena do mais comum para o menos.", "api aparece em 2 erros, e não 3.", "A coluna 3 é o serviço, e não o nível."],
         "passos": ["Linhas com ERROR: 3 (api, banco, api).",
                    "A 4ª coluna (índice 3) é o serviço.",
                    "Contagem: api 2, banco 1."],
         "x": "Cada comando faz uma coisa simples, e o pipe passa a saída de um como entrada do próximo. Em segundos, você sabe qual serviço mais falha."},
        {"k": "saida", "pergunta": "O equivalente a <code>tail -n 3</code> e <code>head -n 2</code> num arquivo de 10 linhas. O que aparece?",
         "codigo": c('''
            linhas = [f"linha {i}" for i in range(1, 11)]
            print(linhas[-3:], linhas[:2])
         '''),
         "opcoes": ["['linha 8', 'linha 9', 'linha 10'] ['linha 1', 'linha 2']", "['linha 1', 'linha 2', 'linha 3'] ['linha 9', 'linha 10']", "['linha 10'] ['linha 1']", "['linha 7', 'linha 8', 'linha 9'] ['linha 1', 'linha 2']"],
         "correta": 0,
         "porques": ["", "Está invertido.", "<code>[-3:]</code> pega 3, e <code>[:2]</code>, 2.", "As 3 últimas são 8, 9 e 10."],
         "passos": ["<code>[-3:]</code>: linhas 8, 9 e 10.",
                    "<code>[:2]</code>: linhas 1 e 2.",
                    "Sai cada lista."],
         "x": "<code>head</code> mostra o começo; <code>tail</code>, o fim. <code>tail -f</code> continua mostrando as linhas novas, ótimo para acompanhar um log de treino."},
        {"k": "saida", "pergunta": "Como o <code>du -sh * | sort -rh | head -n 2</code>: as duas pastas que mais ocupam disco. O que aparece?",
         "codigo": c('''
            pastas = {"dados": 12_400, "modelos": 3_200, "logs": 48_000, "src": 2}     # MB
            maiores = sorted(pastas, key=pastas.get, reverse=True)[:2]
            print(maiores, round(pastas["logs"] / 1024, 1), "GB em logs")
         '''),
         "opcoes": ["['logs', 'dados'] 46.9 GB em logs", "['dados', 'logs'] 46.9 GB em logs", "['logs', 'dados'] 48.0 GB em logs", "['src', 'modelos'] 46.9 GB em logs"],
         "correta": 0,
         "porques": ["", "logs (48.000) é a maior.", "48.000 MB ÷ 1024 = 46.9 GB.", "Essas são as menores."],
         "passos": ["Do maior para o menor: logs, dados, modelos, src.",
                    "Os 2 primeiros: logs e dados.",
                    "48.000 / 1024 ≈ 46.9 GB."],
         "x": "Disco cheio é causa comum de treino que morre no meio. Logs e checkpoints antigos costumam ser os culpados."},
        {"k": "saida", "pergunta": "Como o <code>wc -l dados.csv</code>: quantas linhas o arquivo tem, e quantas são de dados (sem o cabeçalho)?",
         "codigo": c('''
            texto = "id,valor\\n1,10\\n2,20\\n3,30\\n"
            print(len(texto.splitlines()), len(texto.splitlines()) - 1)
         '''),
         "opcoes": ["4 3", "3 2", "4 4", "5 4"],
         "correta": 0,
         "porques": ["", "São 4 linhas, contando o cabeçalho.", "O cabeçalho não é dado: são 3.", r"O <code>\n</code> do fim não cria linha vazia no splitlines."],
         "passos": ["Linhas: id,valor; 1,10; 2,20; 3,30 = 4.",
                    "Sem o cabeçalho: 3.",
                    "Sai <code>4 3</code>."],
         "x": "Contar as linhas antes de abrir um arquivo grande evita surpresas, e confere se a exportação veio inteira."},
        {"k": "lacuna", "pergunta": "Como o <code>grep -v INFO</code>: mostrar só as linhas que não têm INFO. Complete.",
         "codigo": c('''
            linhas = ["INFO ok", "ERROR falhou", "INFO ok"]
            print([l for l in linhas if "INFO" ____ l])
         '''),
         "opcoes": ["not in", "in", "==", "is"], "correta": 0, "saida": "['ERROR falhou']",
         "porques": ["", "<code>in</code> fica com as de INFO.", "O texto inteiro nunca é igual a \"INFO\".", "<code>is</code> compara identidade."],
         "passos": ["Ficam as linhas sem INFO.",
                    "Só \"ERROR falhou\".",
                    "Sai <code>['ERROR falhou']</code>."],
         "x": "<code>-v</code> inverte o filtro: útil para tirar o ruído e ver só o que importa."},
        {"k": "lacuna", "pergunta": "Como o <code>sort -n</code>: ordenar pelo valor numérico, e não como texto. Complete.",
         "codigo": c('''
            valores = ["10", "9", "100"]
            print(sorted(valores, key=____))
         '''),
         "opcoes": ["int", "str", "abs", "ord"], "correta": 0, "saida": "['9', '10', '100']",
         "porques": ["", "Como texto, \"100\" vem antes de \"9\".", "<code>abs</code> não funciona com texto: TypeError.", "<code>ord</code> só aceita um caractere: TypeError."],
         "passos": ["<code>int</code> transforma em número para comparar.",
                    "9 &lt; 10 &lt; 100.",
                    "Sai <code>['9', '10', '100']</code>."],
         "x": "Como texto, \"100\" vem antes de \"9\" (a comparação é caractere por caractere). O <code>-n</code> do sort, como o key=int, compara números."},
        {"k": "erro", "pergunta": "O serviço é a 4ª coluna (no <code>cut -f4</code>, contada a partir de 1). Em qual linha está o erro?",
         "codigo": c('''
            linha = "2026-03-01 10:00 ERROR api timeout"
            servico = linha.split()[4]
            print(servico)
         '''),
         "linha": 2, "correcao": "servico = linha.split()[3]", "saida": "api",
         "passos": ["Na linha 2, o índice 4 é a 5ª coluna: timeout.",
                    "A 4ª coluna é o índice 3.",
                    "Sai <code>api</code>."],
         "x": "O cut conta as colunas a partir de 1; o Python, a partir de 0. Essa diferença de um é um clássico."},
        {"k": "erro", "pergunta": "Como o <code>uniq -c</code>, que só junta linhas iguais vizinhas, a contagem precisa de dados ordenados. Em qual linha está o erro?",
         "codigo": c('''
            from itertools import groupby
            servicos = ["api", "banco", "api"]
            contagem = [(s, len(list(g))) for s, g in groupby(servicos)]
            print(contagem)
         '''),
         "linha": 3, "correcao": "contagem = [(s, len(list(g))) for s, g in groupby(sorted(servicos))]", "saida": "[('api', 2), ('banco', 1)]",
         "passos": ["Na linha 3, sem ordenar, os dois \"api\" ficam separados.",
                    "Ordene antes: <code>sorted(servicos)</code>.",
                    "Sai <code>[('api', 2), ('banco', 1)]</code>."],
         "x": "Por isso o sort vem antes do uniq no pipe: sem ordenar, repetições separadas são contadas como coisas diferentes."},
        {"k": "conceito", "pergunta": "O que estes dois comandos fazem?",
         "codigo": c('''
            nohup python treinar.py > treino.log 2>&1 &
            tail -f treino.log
         '''),
         "opcoes": ["Rodam o treino em segundo plano (ele continua depois de sair do SSH) e acompanham o log ao vivo", "Apagam o log", "Instalam o Python", "Param o treino"],
         "correta": 0,
         "porques": ["", "Nada é apagado.", "Não instala nada.", "Não para o treino."],
         "passos": ["<code>nohup … &amp;</code> roda em segundo plano, mesmo saindo do SSH.",
                    "<code>tail -f</code> mostra o log ao vivo."],
         "x": "O tmux é a alternativa: uma sessão que continua viva e à qual você volta depois."},
        {"k": "conceito", "pergunta": "O que o pipe <code>|</code> faz?",
         "opcoes": ["Manda a saída de um comando como entrada do próximo", "Salva a saída num arquivo", "Roda dois comandos ao mesmo tempo, sem ligação", "Apaga a saída"],
         "correta": 0,
         "porques": ["", "Salvar num arquivo é o <code>&gt;</code>.", "O pipe liga os dois comandos.", "Nada é apagado."],
         "passos": ["A saída do comando da esquerda vira a entrada do da direita.",
                    "Assim os comandos se encadeiam."],
         "x": "Comandos pequenos, encadeados, resolvem problemas grandes. Para salvar num arquivo, o operador é o <code>&gt;</code>."},
    ],

    # ------------------------------------------------------------------ CI/CD
    "CI/CD com GitHub Actions": [
        {"k": "saida", "pergunta": "Um workflow do GitHub Actions, lido como dicionário: os gatilhos e os passos de um job. O que aparece?",
         "codigo": c('''
            workflow = {
                "on": {"push": {"branches": ["main"]}, "pull_request": {}},
                "jobs": {"testes": {"runs-on": "ubuntu-latest", "steps": ["checkout", "setup-python", "pip install", "pytest"]}},
            }
            print(sorted(workflow["on"]), len(workflow["jobs"]["testes"]["steps"]))
         '''),
         "opcoes": ["['pull_request', 'push'] 4", "['push'] 4", "['pull_request', 'push'] 1", "['main'] 4"],
         "correta": 0,
         "porques": ["", "O pull_request também é gatilho.", "São 4 passos.", "\"main\" é o ramo, e não o gatilho."],
         "passos": ["Gatilhos: push e pull_request.",
                    "Passos: 4.",
                    "Sai <code>['pull_request', 'push'] 4</code>."],
         "x": "Gatilhos (on), jobs e passos (steps). Este roda os testes a cada push na main e a cada pull request: é a integração contínua."},
        {"k": "saida", "pergunta": "A condição do job de deploy, como em <code>if: github.event_name == 'push' &amp;&amp; github.ref == 'refs/heads/main'</code>. O que aparece?",
         "codigo": c('''
            def deve_publicar(evento, ref):
                return evento == "push" and ref == "refs/heads/main"

            print(deve_publicar("push", "refs/heads/main"), deve_publicar("pull_request", "refs/heads/main"), deve_publicar("push", "refs/heads/teste"))
         '''),
         "opcoes": ["True False False", "True True False", "True True True", "False False False"],
         "correta": 0,
         "porques": ["", "Pull request não publica.", "Só o primeiro publica.", "O primeiro é push na main: publica."],
         "passos": ["push na main: True.",
                    "pull_request: False.",
                    "push em outro ramo: False."],
         "x": "Os testes rodam em todo pull request; o deploy, só no que entrou na main. Assim nada vai para produção sem passar pela revisão."},
        {"k": "saida", "pergunta": "Jobs com dependências (o <code>needs:</code> do Actions): cada um só roda depois dos que ele precisa. Em que ordem?",
         "codigo": c('''
            jobs = {"testes": [], "build": ["testes"], "deploy": ["build"]}
            ordem, feitos = [], set()
            while len(ordem) < len(jobs):
                for nome, depende in jobs.items():
                    if nome not in feitos and all(d in feitos for d in depende):
                        ordem.append(nome)
                        feitos.add(nome)
            print(ordem)
         '''),
         "opcoes": ["['testes', 'build', 'deploy']", "['deploy', 'build', 'testes']", "['testes', 'deploy', 'build']", "['build', 'testes', 'deploy']"],
         "correta": 0,
         "porques": ["", "Deploy depende de build.", "Deploy precisa do build antes.", "Build depende dos testes."],
         "passos": ["testes não depende de nada: primeiro.",
                    "build depende de testes; deploy, de build.",
                    "Sai <code>['testes', 'build', 'deploy']</code>."],
         "x": "Se os testes falham, o build e o deploy nem começam. É a cadeia que protege a produção."},
        {"k": "saida", "pergunta": "Quais ações não estão com a versão fixa?",
         "codigo": c('''
            acoes = ["actions/checkout@v4", "actions/setup-python@v5", "algum/acao@main"]
            print([a for a in acoes if a.endswith("@main")])
         '''),
         "opcoes": ["['algum/acao@main']", "[]", "['actions/checkout@v4']", "['actions/checkout@v4', 'actions/setup-python@v5', 'algum/acao@main']"],
         "correta": 0,
         "porques": ["", "Uma está em @main.", "checkout está fixa em v4.", "Só a última termina em @main."],
         "passos": ["Procura as que terminam em \"@main\".",
                    "Só algum/acao.",
                    "Sai <code>['algum/acao@main']</code>."],
         "x": "Uma ação em @main pode mudar a qualquer momento, até para algo malicioso. Fixe a versão (nas ações de terceiros, de preferência pelo hash do commit)."},
        {"k": "lacuna", "pergunta": "A chave da nuvem fica nos secrets do repositório, e o workflow a lê pelo contexto secrets. Complete a checagem de que o segredo existe.",
         "codigo": c('''
            secrets = {"AWS_ACCESS_KEY_ID": "***", "AWS_SECRET_ACCESS_KEY": "***"}
            print("AWS_SECRET_ACCESS_KEY" ____ secrets)
         '''),
         "opcoes": ["in", "not in", "==", "is"], "correta": 0, "saida": "True",
         "porques": ["", "A chave existe: not in dá False.", "Texto == dicionário é False.", "<code>is</code> compara identidade: False."],
         "passos": ["<code>in</code> procura a chave no dicionário.",
                    "Ela está lá.",
                    "Sai <code>True</code>."],
         "x": "Os secrets não aparecem no código nem nos logs (o Actions os mascara). Nunca escreva a chave no YAML."},
        {"k": "lacuna", "pergunta": "Uma matriz de testes roda o mesmo job em cada combinação de versão do Python e sistema. Quantas execuções? Complete.",
         "codigo": c('''
            matriz = {"python": ["3.10", "3.11", "3.12"], "os": ["ubuntu-latest", "windows-latest"]}
            print(len(matriz["python"]) ____ len(matriz["os"]), "execuções")
         '''),
         "opcoes": ["*", "+", "-", "//"], "correta": 0, "saida": "6 execuções",
         "porques": ["", "Somar dá 5.", "Subtrair dá 1.", "Dividir dá 1."],
         "passos": ["3 versões do Python.",
                    "2 sistemas.",
                    "3 × 2 = <code>6</code>."],
         "x": "A matriz pega erros que só aparecem numa versão ou num sistema, sem você escrever um job para cada combinação."},
        {"k": "erro", "pergunta": "Um push num ramo de experimento não deveria publicar nada. Em qual linha está o erro?",
         "codigo": c('''
            def deve_publicar(evento, ref):
                return evento == "push"

            print(deve_publicar("push", "refs/heads/experimento"))
         '''),
         "linha": 2, "correcao": '    return evento == "push" and ref == "refs/heads/main"', "saida": "False",
         "passos": ["Na linha 2, qualquer push publica.",
                    "Exija também o ramo main.",
                    "Ramo de experimento: <code>False</code>."],
         "x": "Sem checar o ramo, qualquer push vai para produção. Restrinja o deploy à main (e, de preferência, a um ambiente protegido)."},
        {"k": "erro", "pergunta": "Com os testes falhando, o deploy não deveria rodar. Em qual linha está o erro?",
         "codigo": c('''
            needs = {"deploy": []}
            resultado = {"testes": "falhou"}
            roda_deploy = all(resultado[j] == "passou" for j in needs["deploy"])
            print(roda_deploy)
         '''),
         "linha": 1, "correcao": 'needs = {"deploy": ["testes"]}', "saida": "False",
         "passos": ["Na linha 1, o deploy não depende de nada: <code>all([])</code> é True.",
                    "Ele precisa depender dos testes.",
                    "Com testes falhando: <code>False</code>."],
         "x": "Sem o <code>needs: testes</code>, os jobs rodam em paralelo, e o deploy não espera ninguém. A dependência é o que faz os testes protegerem a produção."},
        {"k": "conceito", "pergunta": "O que é CI (integração contínua)?",
         "opcoes": ["Rodar testes e checagens automaticamente a cada mudança enviada", "Publicar manualmente toda sexta-feira", "Escrever a documentação", "Comprar servidores"],
         "correta": 0,
         "porques": ["", "Manual e toda sexta é o contrário.", "Documentação é outra coisa.", "Servidores são outra coisa."],
         "passos": ["A cada mudança enviada, os testes rodam sozinhos.",
                    "Problemas aparecem antes de entrar na main."],
         "x": "CD (entrega contínua) é o passo seguinte: publicar automaticamente o que passou."},
        {"k": "conceito", "pergunta": "Quando este workflow roda?",
         "codigo": c('''
            on:
              pull_request:
            jobs:
              testes:
                runs-on: ubuntu-latest
                steps:
                  - uses: actions/checkout@v4
                  - uses: actions/setup-python@v5
                    with:
                      python-version: "3.12"
                  - run: pip install -r requirements.txt
                  - run: pytest
         '''),
         "opcoes": ["A cada pull request aberto ou atualizado", "Uma vez por dia", "Só quando alguém aperta um botão", "Nunca"],
         "correta": 0,
         "porques": ["", "Não há agendamento.", "Não há gatilho manual.", "Há gatilho: pull_request."],
         "passos": ["O gatilho é pull_request.",
                    "Roda quando um PR é aberto ou atualizado."],
         "x": "Com isso, cada PR mostra se os testes passaram antes de alguém revisar."},
    ],

    # ------------------------------------------------------------------ Kubernetes
    "Kubernetes (noção)": [
        {"k": "saida", "pergunta": "O modelo declarativo: você diz quantas réplicas quer, e o Kubernetes corrige a diferença. Com 2 rodando e 3 desejadas, o que aparece?",
         "codigo": c('''
            desejado = 3
            atual = ["pod-a", "pod-b"]
            while len(atual) < desejado:
                atual.append(f"pod-novo-{len(atual)}")
            print(len(atual), atual[-1])
         '''),
         "opcoes": ["3 pod-novo-2", "2 pod-b", "3 pod-novo-3", "4 pod-novo-3"],
         "correta": 0,
         "porques": ["", "O laço sobe um pod novo.", "O novo usa o tamanho antes de entrar: 2.", "Para em 3."],
         "passos": ["Atual: 2, desejado: 3.",
                    "Sobe \"pod-novo-2\" (o len era 2).",
                    "Sai <code>3 pod-novo-2</code>."],
         "x": "Você não manda \"suba um pod\"; você declara \"quero 3\". Se um pod morrer, o laço de reconciliação sobe outro sozinho."},
        {"k": "saida", "pergunta": "Um dos três pods falhou. O que o Kubernetes enxerga, e quantos pods novos ele cria?",
         "codigo": c('''
            desejado = 3
            pods = {"a": "rodando", "b": "falhou", "c": "rodando"}
            vivos = [p for p, e in pods.items() if e == "rodando"]
            criar = desejado - len(vivos)
            print(vivos, criar)
         '''),
         "opcoes": ["['a', 'c'] 1", "['a', 'b', 'c'] 0", "['b'] 2", "['a', 'c'] 0"],
         "correta": 0,
         "porques": ["", "O b falhou: não conta.", "Vivos são a e c.", "Falta 1 pod."],
         "passos": ["Vivos: a e c.",
                    "3 − 2 = 1.",
                    "Sai <code>['a', 'c'] 1</code>."],
         "x": "O estado desejado continua 3; o atual caiu para 2. A diferença vira uma ação: subir 1 pod."},
        {"k": "saida", "pergunta": "Um service distribui os pedidos entre os pods (aqui, em rodízio). Para 5 pedidos, o que aparece?",
         "codigo": c('''
            pods = ["pod-a", "pod-b", "pod-c"]
            pedidos = range(5)
            print([pods[i % len(pods)] for i in pedidos])
         '''),
         "opcoes": ["['pod-a', 'pod-b', 'pod-c', 'pod-a', 'pod-b']", "['pod-a', 'pod-a', 'pod-a', 'pod-a', 'pod-a']", "['pod-a', 'pod-b', 'pod-c']", "['pod-c', 'pod-b', 'pod-a', 'pod-c', 'pod-b']"],
         "correta": 0,
         "porques": ["", "O rodízio troca de pod.", "São 5 pedidos.", "A ordem começa no pod-a."],
         "passos": ["Pedidos 0, 1, 2: a, b, c.",
                    "Pedidos 3, 4: voltam ao a e ao b.",
                    "Sai a lista com 5 pods."],
         "x": "O service dá um endereço fixo para um grupo de pods que nascem e morrem. Quem chama não precisa saber qual pod responde."},
        {"k": "saida", "pergunta": "Escala automática (HPA): com 4 réplicas usando 90% de CPU e alvo de 60%, quantas réplicas o Kubernetes pede?",
         "codigo": c('''
            import math
            uso_atual, alvo, replicas = 90, 60, 4         # % de CPU
            novas = math.ceil(replicas * uso_atual / alvo)
            print(novas)
         '''),
         "opcoes": ["6", "4", "3", "9"],
         "correta": 0,
         "porques": ["", "Uso acima do alvo pede mais réplicas.", "Isso reduziria.", "9 seria com outra conta."],
         "passos": ["4 × 90 / 60 = 6.",
                    "ceil(6) = 6.",
                    "Sai <code>6</code>."],
         "x": "Réplicas × uso ÷ alvo. Com mais réplicas dividindo a carga, o uso de cada uma volta para perto dos 60%."},
        {"k": "lacuna", "pergunta": "No deployment, o número de cópias desejadas fica num campo próprio. Complete.",
         "codigo": c('''
            deployment = {"kind": "Deployment", "spec": {"replicas": 3, "template": {"containers": [{"image": "minha-api:1.0"}]}}}
            print(deployment["spec"]["____"])
         '''),
         "opcoes": ["replicas", "template", "kind", "image"], "correta": 0, "saida": "3",
         "porques": ["", "template é o modelo do pod.", "kind fica fora de spec: KeyError.", "image fica dentro de template: KeyError."],
         "passos": ["O número de cópias é replicas.",
                    "spec[\"replicas\"] = 3.",
                    "Sai <code>3</code>."],
         "x": "Mudar de 3 para 5 é só editar esse número e aplicar: o Kubernetes faz o resto."},
        {"k": "lacuna", "pergunta": "Atualização gradual (rolling update): os pods da versão nova substituem os antigos, um por vez. Complete.",
         "codigo": c('''
            pods = ["v1", "v1", "v1"]
            for i in range(len(pods)):
                pods[i] = "____"
                print(pods)
         '''),
         "opcoes": ["v2", "v1", "v3", "v0"], "correta": 0, "saida": "['v2', 'v1', 'v1']\n['v2', 'v2', 'v1']\n['v2', 'v2', 'v2']",
         "porques": ["", "v1 não troca nada.", "A nova versão é v2.", "v0 seria voltar."],
         "passos": ["Um pod por vez vira v2.",
                    "Depois de cada troca, imprime a lista.",
                    "No fim, todos v2."],
         "x": "Sempre há pods respondendo durante a troca, e, se a versão nova falhar nas checagens de saúde, a troca para e dá para voltar."},
        {"k": "erro", "pergunta": "Com 2 pods rodando e 3 desejados, o Kubernetes deveria subir mais um. Em qual linha está o erro?",
         "codigo": c('''
            desejado = 3
            atual = ["a", "b"]
            diferenca = len(atual) - desejado
            atual += [f"novo-{i}" for i in range(max(diferenca, 0))]
            print(len(atual))
         '''),
         "linha": 3, "correcao": "diferenca = desejado - len(atual)", "saida": "3",
         "passos": ["Na linha 3, 2 − 3 = −1: nada sobe.",
                    "A diferença é desejado − atual = 1.",
                    "Sai <code>3</code>."],
         "x": "A diferença é desejado − atual. Com o sinal trocado, o sistema achava que estava sobrando pod."},
        {"k": "erro", "pergunta": "Com a CPU acima do alvo, o número de réplicas deveria subir. Em qual linha está o erro?",
         "codigo": c('''
            import math
            uso_atual, alvo, replicas = 90, 60, 4
            novas = math.ceil(replicas * alvo / uso_atual)
            print(novas)
         '''),
         "linha": 3, "correcao": "novas = math.ceil(replicas * uso_atual / alvo)", "saida": "6",
         "passos": ["Na linha 3, a razão invertida dá 4 × 60 / 90 ≈ 2.7 → 3.",
                    "O certo é uso / alvo.",
                    "4 × 1.5 = <code>6</code>."],
         "x": "Com a razão invertida, o sistema reduziria as réplicas justamente quando a carga está alta."},
        {"k": "conceito", "pergunta": "O que é um pod?",
         "opcoes": ["A menor unidade do Kubernetes: um ou mais contêineres rodando juntos", "Um servidor físico", "Um arquivo YAML", "Um banco de dados"],
         "correta": 0,
         "porques": ["", "Servidor físico é o nó.", "YAML é a descrição.", "Banco de dados é outra coisa."],
         "passos": ["O pod é a menor unidade.",
                    "Tem um ou mais contêineres rodando juntos."],
         "x": "O deployment cuida das réplicas de pods; o service dá um endereço estável para elas."},
        {"k": "conceito", "pergunta": "Quando NÃO vale a pena usar Kubernetes?",
         "opcoes": ["Num projeto pequeno ou com pouca gente: um contêiner gerenciado resolve com muito menos trabalho", "Quando há muitos serviços e equipes", "Quando a escala é enorme", "Sempre vale"],
         "correta": 0,
         "porques": ["", "Muitos serviços e equipes é quando vale.", "Escala grande é quando vale.", "Nem sempre vale."],
         "passos": ["O Kubernetes dá trabalho para operar.",
                    "Em projeto pequeno, um contêiner gerenciado basta."],
         "x": "O Kubernetes resolve problemas de escala com um custo alto de operação. Use quando a escala justificar."},
    ],

    # ------------------------------------------------------------------ Filas
    "Filas e processamento assíncrono": [
        {"k": "saida", "pergunta": "A API recebe tarefas longas: em vez de esperar, devolve um id na hora e põe a tarefa na fila. O que aparece?",
         "codigo": c('''
            import itertools
            fila, status = [], {}
            ids = itertools.count(1)

            def receber(tarefa):
                id_ = next(ids)
                fila.append((id_, tarefa))
                status[id_] = "na fila"
                return {"id": id_, "status": "na fila"}

            print(receber("resumir PDF"), receber("transcrever áudio"), len(fila))
         '''),
         "opcoes": ["{'id': 1, 'status': 'na fila'} {'id': 2, 'status': 'na fila'} 2", "{'id': 1, 'status': 'pronto'} {'id': 2, 'status': 'pronto'} 0", "{'id': 1, 'status': 'na fila'} {'id': 1, 'status': 'na fila'} 2", "{'id': 0, 'status': 'na fila'} {'id': 1, 'status': 'na fila'} 2"],
         "correta": 0,
         "porques": ["", "A tarefa fica na fila; não fica pronta.", "Cada tarefa ganha um id novo.", "<code>count(1)</code> começa em 1."],
         "passos": ["Primeira tarefa: id 1, na fila.",
                    "Segunda: id 2.",
                    "A fila tem 2."],
         "x": "A API responde em milissegundos (com 202 Accepted e o id). Trabalhadores em segundo plano pegam as tarefas da fila, e o cliente consulta o status pelo id."},
        {"k": "saida", "pergunta": "Um trabalhador processa a fila, na ordem de chegada, e atualiza o status. O que aparece?",
         "codigo": c('''
            fila = [(1, "resumir"), (2, "traduzir")]
            status = {1: "na fila", 2: "na fila"}
            while fila:
                id_, tarefa = fila.pop(0)
                status[id_] = f"pronto: {tarefa}"
            print(status)
         '''),
         "opcoes": ["{1: 'pronto: resumir', 2: 'pronto: traduzir'}", "{1: 'na fila', 2: 'na fila'}", "{1: 'pronto: traduzir', 2: 'pronto: resumir'}", "{}"],
         "correta": 0,
         "porques": ["", "O laço processa as duas.", "A ordem é a de chegada.", "O status não é apagado."],
         "passos": ["Pega 1: pronto: resumir.",
                    "Pega 2: pronto: traduzir.",
                    "Sai o dicionário atualizado."],
         "x": "Se a fila crescer, basta subir mais trabalhadores: a API continua respondendo rápido."},
        {"k": "saida", "pergunta": "Cada tarefa tem até 3 tentativas; a que falha em todas vai para a fila de mortos. O que aparece?",
         "codigo": c('''
            falhas = {"t1": 0, "t2": 5}        # quantas vezes cada tarefa ainda vai falhar
            mortos, feitos = [], []
            for tarefa in ["t1", "t2"]:
                for tentativa in range(3):
                    if falhas[tarefa] == 0:
                        feitos.append(tarefa)
                        break
                    falhas[tarefa] -= 1
                else:
                    mortos.append(tarefa)
            print(feitos, mortos)
         '''),
         "opcoes": ["['t1'] ['t2']", "['t1', 't2'] []", "[] ['t1', 't2']", "['t2'] ['t1']"],
         "correta": 0,
         "porques": ["", "t2 falha nas 3 tentativas.", "t1 funciona de primeira.", "Está invertido."],
         "passos": ["t1: sem falhas, feito.",
                    "t2: falha 3 vezes, o for termina sem break.",
                    "O else manda t2 para os mortos."],
         "x": "A fila de mortos guarda as tarefas que não deram certo, para alguém investigar, em vez de serem tentadas para sempre ou sumirem."},
        {"k": "saida", "pergunta": "A mesma mensagem chegou duas vezes (acontece com filas). Com o controle pelo id do pedido, qual o saldo?",
         "codigo": c('''
            saldo = {"ana": 100}
            processados = set()

            def creditar(id_pedido, cliente, valor):
                if id_pedido in processados:
                    return
                processados.add(id_pedido)
                saldo[cliente] += valor

            creditar("p1", "ana", 50)
            creditar("p1", "ana", 50)          # a mesma mensagem chegou duas vezes
            print(saldo["ana"])
         '''),
         "opcoes": ["150", "200", "100", "50"],
         "correta": 0,
         "porques": ["", "A repetição é ignorada.", "O crédito acontece uma vez.", "Somar 50 a 100 dá 150."],
         "passos": ["Primeira: p1 não processado, credita 50.",
                    "Segunda: p1 já processado, ignora.",
                    "Sai <code>150</code>."],
         "x": "Tarefa idempotente: rodar duas vezes dá o mesmo resultado que rodar uma. Com novas tentativas, mensagens repetidas são normais, e o sistema precisa aguentar."},
        {"k": "lacuna", "pergunta": "Numa fila, a primeira tarefa que chegou é a primeira a ser atendida. Complete.",
         "codigo": c('''
            fila = ["primeira", "segunda", "terceira"]
            print(fila.pop(____))
         '''),
         "opcoes": ["0", "-1", "1", "2"], "correta": 0, "saida": "primeira",
         "porques": ["", "<code>-1</code> pega o último.", "1 pega o segundo.", "2 pega o último."],
         "passos": ["A primeira que chegou está na posição 0.",
                    "<code>pop(0)</code> a tira.",
                    "Sai <code>primeira</code>."],
         "x": "Para filas em Python, prefira <code>collections.deque</code> (o popleft é rápido); em produção, um serviço como RabbitMQ, SQS ou Redis."},
        {"k": "lacuna", "pergunta": "Ao aceitar uma tarefa que ainda vai ser processada, a API devolve o código que significa \"recebido, em andamento\". Complete.",
         "codigo": c('''
            codigos = {200: "OK", 201: "Created", 202: "Accepted", 204: "No Content"}
            print(codigos[____])
         '''),
         "opcoes": ["202", "200", "201", "204"], "correta": 0, "saida": "Accepted",
         "porques": ["", "200 é sucesso já concluído.", "201 é recurso criado.", "204 é sucesso sem conteúdo."],
         "passos": ["Recebido e em andamento é 202.",
                    "codigos[202] = \"Accepted\".",
                    "Sai <code>Accepted</code>."],
         "x": "202 Accepted diz que o pedido foi aceito, mas não terminou. O corpo traz o id para consultar o status depois."},
        {"k": "erro", "pergunta": "A mesma mensagem foi entregue duas vezes, em horários diferentes, e o crédito deveria acontecer uma vez só. Em qual linha está o erro?",
         "codigo": c('''
            saldo = {"ana": 100}
            processados = set()

            def creditar(mensagem):
                chave = mensagem["recebida_em"]
                if chave in processados:
                    return
                processados.add(chave)
                saldo[mensagem["cliente"]] += mensagem["valor"]

            creditar({"id": "p1", "cliente": "ana", "valor": 50, "recebida_em": "10:00:01"})
            creditar({"id": "p1", "cliente": "ana", "valor": 50, "recebida_em": "10:00:07"})
            print(saldo["ana"])
         '''),
         "linha": 5, "correcao": '    chave = mensagem["id"]', "saida": "150",
         "passos": ["Na linha 5, a chave é o horário, que muda a cada entrega: credita duas vezes.",
                    "Use o id do pedido.",
                    "Sai <code>150</code>."],
         "x": "A chave de idempotência precisa identificar a tarefa (o id do pedido), e não a entrega: cada nova entrega tem outro horário."},
        {"k": "erro", "pergunta": "Cada tarefa deveria ter no máximo 3 tentativas antes de ir para a fila de mortos. Em qual linha está o erro?",
         "codigo": c('''
            falhas_restantes = 10
            tentativas_max = 3
            for tentativa in range(falhas_restantes + 1):
                if falhas_restantes == 0:
                    break
                falhas_restantes -= 1
            print("fila de mortos" if falhas_restantes > 0 else "processada", tentativa + 1)
         '''),
         "linha": 3, "correcao": "for tentativa in range(tentativas_max):", "saida": "fila de mortos 3",
         "passos": ["Na linha 3, o laço vai até as falhas acabarem: 11 tentativas.",
                    "Limite a 3.",
                    "Ainda sobram falhas: <code>fila de mortos 3</code>."],
         "x": "Sem limite, uma tarefa problemática ocupa o trabalhador por muito tempo (ou para sempre). O limite separa o temporário do que precisa de investigação."},
        {"k": "conceito", "pergunta": "O que a API devolve ao receber uma tarefa longa?",
         "opcoes": ["Um id (e o status inicial), para o cliente acompanhar depois", "O resultado pronto, depois de 10 minutos", "Nada", "Um erro 500"],
         "correta": 0,
         "porques": ["", "Esperar 10 minutos trava quem chamou.", "Sem resposta, o cliente não sabe o que houve.", "Não é erro: a tarefa foi aceita."],
         "passos": ["A API não espera a tarefa terminar.",
                    "Devolve um id para o cliente acompanhar."],
         "x": "O cliente consulta o status pelo id (ou recebe um aviso, por webhook, quando terminar)."},
        {"k": "conceito", "pergunta": "Por que separar a API e os trabalhadores com uma fila?",
         "opcoes": ["A API responde rápido, e os picos ficam na fila, processados no ritmo que os trabalhadores aguentam", "Para gastar mais servidores", "Porque a API não pode chamar funções", "Para esconder erros"],
         "correta": 0,
         "porques": ["", "O objetivo não é gastar mais.", "A API pode chamar funções.", "Não esconde erros."],
         "passos": ["A API só põe na fila e responde.",
                    "Os trabalhadores processam no ritmo deles."],
         "x": "A fila amortece os picos: nada se perde quando chegam mil pedidos de uma vez."},
    ],

    # ------------------------------------------------------------------ Redis e Postgres
    "Redis, Postgres e pgvector": [
        {"k": "saida", "pergunta": "Um cache com tempo de expiração (TTL de 60 segundos), lido aos 30 e aos 90 segundos. O que aparece?",
         "codigo": c('''
            cache = {}

            def guardar(chave, valor, agora, ttl):
                cache[chave] = (valor, agora + ttl)

            def ler(chave, agora):
                valor, expira = cache.get(chave, (None, 0))
                return valor if agora < expira else None

            guardar("cotacao", 5.12, agora=0, ttl=60)
            print(ler("cotacao", agora=30), ler("cotacao", agora=90))
         '''),
         "opcoes": ["5.12 None", "5.12 5.12", "None None", "None 5.12"],
         "correta": 0,
         "porques": ["", "Aos 90, passou do TTL.", "Aos 30, ainda vale.", "Está invertido."],
         "passos": ["Expira em 0 + 60 = 60.",
                    "Aos 30: vale, 5.12.",
                    "Aos 90: expirou, None."],
         "x": "O TTL faz o cache se renovar sozinho: nada de servir a cotação de ontem. No Redis: <code>SET cotacao 5.12 EX 60</code>."},
        {"k": "saida", "pergunta": "Leituras passando por um cache antes do banco. Quantos acertos de cache, e quantas idas ao banco?",
         "codigo": c('''
            cache, acertos, chamadas_ao_banco = {}, 0, 0
            for chave in ["a", "b", "a", "a", "c", "b"]:
                if chave in cache:
                    acertos += 1
                else:
                    chamadas_ao_banco += 1
                    cache[chave] = f"valor de {chave}"
            print(acertos, chamadas_ao_banco)
         '''),
         "opcoes": ["3 3", "6 0", "0 6", "2 4"],
         "correta": 0,
         "porques": ["", "A primeira leitura de cada chave vai ao banco.", "As repetidas acertam o cache.", "São 3 acertos: a, a e b."],
         "passos": ["a, b e c: primeira vez, vão ao banco (3).",
                    "a, a e b repetidos: cache (3).",
                    "Sai <code>3 3</code>."],
         "x": "Metade das leituras nem chegou ao Postgres. Para dados lidos muitas vezes e que mudam pouco, o Redis na frente alivia o banco e responde em microssegundos."},
        {"k": "saida", "pergunta": "Limite de 3 pedidos por minuto por usuário, contado com uma chave por minuto (como o INCR do Redis). O que aparece?",
         "codigo": c('''
            contadores = {}
            limite = 3

            def permitir(usuario, minuto):
                chave = f"{usuario}:{minuto}"
                contadores[chave] = contadores.get(chave, 0) + 1
                return contadores[chave] <= limite

            print([permitir("ana", 10) for _ in range(4)], permitir("ana", 11))
         '''),
         "opcoes": ["[True, True, True, False] True", "[True, True, True, True] True", "[True, True, True, False] False", "[False, False, False, False] True"],
         "correta": 0,
         "porques": ["", "O 4º pedido passa do limite.", "No minuto 11, o contador recomeça.", "Os 3 primeiros passam."],
         "passos": ["Minuto 10: 1, 2, 3 passam; o 4º não.",
                    "Minuto 11: chave nova, começa em 1.",
                    "Sai <code>[True, True, True, False] True</code>."],
         "x": "Contadores rápidos e temporários são trabalho do Redis (com TTL na chave). O que precisa durar (pedidos, usuários) fica no Postgres."},
        {"k": "saida", "pergunta": "O que uma consulta com pgvector faz, imitada em Python: filtra pela empresa, ordena pela distância ao vetor da pergunta e pega o primeiro. O que aparece?",
         "codigo": c('''
            import math
            docs = [
                {"titulo": "trocas", "empresa": "loja", "vetor": (0.9, 0.1)},
                {"titulo": "frete", "empresa": "loja", "vetor": (0.1, 0.9)},
                {"titulo": "trocas", "empresa": "outra", "vetor": (0.95, 0.05)},
            ]
            consulta = (1.0, 0.0)
            candidatos = [d for d in docs if d["empresa"] == "loja"]              # WHERE empresa = 'loja'
            candidatos.sort(key=lambda d: math.dist(d["vetor"], consulta))        # ORDER BY vetor <-> consulta
            print([(d["titulo"], d["empresa"]) for d in candidatos[:1]])          # LIMIT 1
         '''),
         "opcoes": ["[('trocas', 'loja')]", "[('trocas', 'outra')]", "[('frete', 'loja')]", "[]"],
         "correta": 0,
         "porques": ["", "O filtro tira a outra empresa.", "frete está mais longe da consulta.", "Há dois documentos da loja."],
         "passos": ["Filtra: só os da loja.",
                    "O mais perto de (1, 0) é trocas (0.9, 0.1).",
                    "Sai <code>[('trocas', 'loja')]</code>."],
         "x": "Sem o filtro, o mais próximo seria o documento da outra empresa. Com o pgvector, o RAG usa SQL normal: filtros, permissões e busca vetorial no mesmo banco."},
        {"k": "lacuna", "pergunta": "O valor guardado vale até o segundo 60. Aos 75 segundos, ele ainda vale? Complete a checagem.",
         "codigo": c('''
            expira_em, agora = 60, 75
            valido = agora ____ expira_em
            print(valido)
         '''),
         "opcoes": ["<", ">", ">=", "!="], "correta": 0, "saida": "False",
         "porques": ["", "75 &gt; 60 é True: diria que vale.", "75 &gt;= 60 é True.", "75 != 60 é True."],
         "passos": ["Vale enquanto agora &lt; expira.",
                    "75 &lt; 60 é False.",
                    "Sai <code>False</code>."],
         "x": "Depois de expirar, a leitura vai ao banco e o cache é preenchido de novo, com o valor atualizado."},
        {"k": "lacuna", "pergunta": "Escolhendo onde guardar cada dado: o permanente no Postgres; o rápido e temporário no Redis. Complete.",
         "codigo": c('''
            onde = {"pedidos": "Postgres", "sessão do usuário (30 min)": "Redis", "contador de limite por minuto": "____"}
            print(onde["contador de limite por minuto"] == onde["sessão do usuário (30 min)"])
         '''),
         "opcoes": ["Redis", "Postgres", "CSV", "Git"], "correta": 0, "saida": "True",
         "porques": ["", "Postgres é para o que dura.", "CSV não é banco de produção.", "Git não guarda dados de execução."],
         "passos": ["Contador por minuto é rápido e temporário.",
                    "Vai no Redis, como a sessão.",
                    "Sai <code>True</code>."],
         "x": "Contadores por minuto e sessões nascem, mudam muito e expiram: Redis. Pedidos e usuários precisam durar e ser consultados: Postgres."},
        {"k": "erro", "pergunta": "O TTL de 60 segundos deveria fazer o valor expirar: uma hora depois, a leitura deveria vir vazia. Em qual linha está o erro?",
         "codigo": c('''
            cache = {}

            def guardar(chave, valor, agora, ttl):
                expira = float("inf")
                cache[chave] = (valor, expira)

            def ler(chave, agora):
                valor, expira = cache[chave]
                return valor if agora < expira else None

            guardar("cotacao", 5.12, agora=0, ttl=60)
            print(ler("cotacao", agora=3600))
         '''),
         "linha": 4, "correcao": "    expira = agora + ttl", "saida": "None",
         "passos": ["Na linha 4, o valor nunca expira.",
                    "Expira em agora + ttl = 60.",
                    "Aos 3600: <code>None</code>."],
         "x": "Cache sem expiração vira uma fonte de dados velhos. Todo valor no cache precisa de um TTL."},
        {"k": "erro", "pergunta": "Os documentos de outras empresas deveriam ser filtrados antes de pegar o mais próximo. Em qual linha está o erro?",
         "codigo": c('''
            import math
            docs = [
                {"titulo": "trocas", "empresa": "outra", "vetor": (0.95, 0.05)},
                {"titulo": "trocas", "empresa": "loja", "vetor": (0.9, 0.1)},
            ]
            consulta = (1.0, 0.0)
            mais_perto = sorted(docs, key=lambda d: math.dist(d["vetor"], consulta))[:1]
            resultado = [d["empresa"] for d in mais_perto if d["empresa"] == "loja"]
            print(resultado)
         '''),
         "linha": 7, "correcao": 'mais_perto = sorted([d for d in docs if d["empresa"] == "loja"], key=lambda d: math.dist(d["vetor"], consulta))[:1]', "saida": "['loja']",
         "passos": ["Na linha 7, o mais perto é o da outra empresa; o filtro depois deixa a lista vazia.",
                    "Filtre antes de pegar o mais perto.",
                    "Sai <code>['loja']</code>."],
         "x": "Filtrar depois do LIMIT pode deixar a resposta vazia (ou errada). No SQL com pgvector, o WHERE vem junto da busca, na mesma consulta."},
        {"k": "conceito", "pergunta": "O que o pgvector acrescenta ao Postgres?",
         "opcoes": ["Um tipo de coluna para vetores e operadores de distância, com índices para busca vetorial", "Um cache em memória", "Uma fila de mensagens", "Um servidor web"],
         "correta": 0,
         "porques": ["", "Cache em memória é o Redis.", "Fila é outra ferramenta.", "Servidor web é outra coisa."],
         "passos": ["O pgvector cria o tipo vetor no Postgres.",
                    "E operadores de distância com índices."],
         "x": "Com ele, embeddings, metadados e permissões ficam no mesmo banco, e a busca é uma consulta SQL."},
        {"k": "conceito", "pergunta": "O Redis caiu e reiniciou vazio. O que deveria acontecer com o sistema?",
         "opcoes": ["Continuar funcionando, mais lento, buscando no Postgres e reconstruindo o cache", "Perder os pedidos dos clientes", "Parar até alguém restaurar o Redis", "Apagar o Postgres"],
         "correta": 0,
         "porques": ["", "Pedidos ficam no Postgres.", "O sistema pode ir ao banco.", "O Postgres não é afetado."],
         "passos": ["O Redis é só cache.",
                    "Sem ele, as leituras vão ao Postgres e o cache se refaz."],
         "x": "Se perder o Redis significa perder dados, ele está sendo usado para o que não devia: o que é permanente mora no Postgres."},
    ],

    # ------------------------------------------------------------------ Gradio e Streamlit
    "Interfaces com Gradio e Streamlit": [
        {"k": "saida", "pergunta": "No <code>gr.ChatInterface</code>, a sua função recebe a mensagem e o histórico, e devolve a resposta. Simulando duas mensagens, o que aparece?",
         "codigo": c('''
            def responder(mensagem, historico):
                return f"Você disse: {mensagem} (mensagem {len(historico) + 1})"

            historico = []
            for m in ["oi", "tudo bem?"]:
                resposta = responder(m, historico)
                historico.append((m, resposta))
            print(historico[-1][1])
         '''),
         "opcoes": ["Você disse: tudo bem? (mensagem 2)", "Você disse: oi (mensagem 1)", "Você disse: tudo bem? (mensagem 1)", "tudo bem?"],
         "correta": 0,
         "porques": ["", "Essa é a primeira resposta; o print mostra a última.", "Na segunda chamada, o histórico já tem 1: mensagem 2.", "<code>[-1][1]</code> é a resposta, e não a mensagem."],
         "passos": ["Primeira: histórico vazio → \"mensagem 1\".",
                    "Segunda: histórico com 1 → \"mensagem 2\".",
                    "O print mostra a última resposta."],
         "x": "Você escreve só a função; o Gradio monta a tela de chat, guarda o histórico e chama a função a cada mensagem."},
        {"k": "saida", "pergunta": "No Streamlit, cada interação roda o script inteiro de novo. Com um cache no carregamento do modelo (como o <code>@st.cache_resource</code>), o que aparece depois de 3 cliques?",
         "codigo": c('''
            execucoes_do_script = 0
            carregamentos = 0
            cache = {}

            def carregar_modelo():
                global carregamentos
                if "modelo" not in cache:
                    carregamentos += 1
                    cache["modelo"] = "modelo pronto"
                return cache["modelo"]

            for interacao in range(3):          # cada clique roda o script de novo
                execucoes_do_script += 1
                carregar_modelo()
            print(execucoes_do_script, carregamentos)
         '''),
         "opcoes": ["3 1", "3 3", "1 1", "1 3"],
         "correta": 0,
         "porques": ["", "O cache evita recarregar.", "O script roda nas 3 interações.", "O script roda 3 vezes."],
         "passos": ["O script roda 3 vezes.",
                    "O modelo é carregado só na primeira.",
                    "Sai <code>3 1</code>."],
         "x": "Sem o cache, o modelo seria carregado a cada clique. Com ele, carrega uma vez e é reaproveitado."},
        {"k": "saida", "pergunta": "Com <code>gr.Interface(fn=classificar, inputs=[\"text\", gr.Slider(0, 1)], outputs=\"text\")</code>, cada componente de entrada vira um argumento da função, na ordem. Simulando duas chamadas, o que aparece?",
         "codigo": c('''
            def classificar(texto, limite):
                nota = min(1.0, len(texto) / 100)
                return "longo" if nota >= limite else "curto"

            entradas = [("Olá", 0.5), ("x" * 80, 0.5)]
            print([classificar(t, l) for t, l in entradas])
         '''),
         "opcoes": ["['curto', 'longo']", "['longo', 'curto']", "['curto', 'curto']", "['longo', 'longo']"],
         "correta": 0,
         "porques": ["", "Está invertido.", "80 caracteres dão nota 0.8: longo.", "\"Olá\" dá 0.03: curto."],
         "passos": ["\"Olá\": 3 / 100 = 0.03 &lt; 0.5: curto.",
                    "80 \"x\": 0.8 ≥ 0.5: longo.",
                    "Sai <code>['curto', 'longo']</code>."],
         "x": "O Gradio liga os componentes aos argumentos pela posição: a caixa de texto vira texto; o slider, limite."},
        {"k": "saida", "pergunta": "Escolhendo a ferramenta pelo tipo de interface. O que aparece?",
         "codigo": c('''
            uso = {"demo de um modelo com entrada e saída": "Gradio", "painel com filtros e gráficos": "Streamlit", "chat com histórico": "Gradio"}
            print(list(uso.values()).count("Gradio"), uso["painel com filtros e gráficos"])
         '''),
         "opcoes": ["2 Streamlit", "3 Gradio", "1 Streamlit", "2 Gradio"],
         "correta": 0,
         "porques": ["", "São 2 Gradio, e o painel é Streamlit.", "\"Gradio\" aparece 2 vezes.", "O painel é Streamlit."],
         "passos": ["Gradio: demo e chat = 2.",
                    "Painel: Streamlit.",
                    "Sai <code>2 Streamlit</code>."],
         "x": "Gradio: uma função vira interface em poucas linhas, ótimo para demos de modelos. Streamlit: um script vira um app de dados, ótimo para dashboards."},
        {"k": "lacuna", "pergunta": "A função do chat precisa entregar a resposta ao Gradio. Complete.",
         "codigo": c('''
            def responder(mensagem, historico):
                ____ f"Eco: {mensagem}"

            print(responder("oi", []))
         '''),
         "opcoes": ["return", "print", "yield", "pass"], "correta": 0, "saida": "Eco: oi",
         "porques": ["", "<code>print</code> sem parênteses é erro de sintaxe.", "<code>yield</code> vira um gerador.", "<code>pass</code> seguido de texto é erro de sintaxe."],
         "passos": ["A função precisa devolver a resposta.",
                    "<code>return</code> devolve.",
                    "Sai <code>Eco: oi</code>."],
         "x": "Com <code>yield</code> em vez de return, dá para entregar a resposta aos poucos (streaming), e o Gradio vai mostrando."},
        {"k": "lacuna", "pergunta": "Imitando o cache de recursos do Streamlit com o <code>lru_cache</code> do Python: o modelo deveria ser carregado uma vez só. Complete.",
         "codigo": c('''
            from functools import lru_cache
            cargas = 0

            @____
            def carregar_modelo():
                global cargas
                cargas += 1
                return "modelo"

            carregar_modelo()
            carregar_modelo()
            print(cargas)
         '''),
         "opcoes": ["lru_cache", "staticmethod", "property", "classmethod"], "correta": 0, "saida": "1",
         "porques": ["", "<code>staticmethod</code> não guarda resultado: 2 cargas.", "<code>property</code> fora de classe dá TypeError.", "<code>classmethod</code> fora de classe dá TypeError."],
         "passos": ["<code>lru_cache</code> guarda o resultado da primeira chamada.",
                    "A segunda chamada usa o guardado.",
                    "Sai <code>1</code>."],
         "x": "No Streamlit, <code>@st.cache_resource</code> faz o mesmo para modelos e conexões; <code>@st.cache_data</code>, para resultados de consultas."},
        {"k": "erro", "pergunta": "O <code>ChatInterface</code> chama a sua função com dois argumentos: a mensagem e o histórico (aqui, uma imitação). Em qual linha está o erro?",
         "codigo": c('''
            def responder(mensagem):
                return f"Eco: {mensagem}"

            def chat(fn, mensagens):
                historico = []
                for m in mensagens:
                    historico.append((m, fn(m, historico)))
                return historico[-1][1]

            print(chat(responder, ["oi"]))
         '''),
         "linha": 1, "correcao": "def responder(mensagem, historico):", "saida": "Eco: oi",
         "passos": ["Na linha 1, a função aceita só a mensagem.",
                    "O chat chama com dois argumentos: TypeError.",
                    "Acrescente o histórico: <code>Eco: oi</code>."],
         "x": "Mesmo que você não use o histórico, a função precisa aceitá-lo. O erro só aparece quando alguém manda a primeira mensagem."},
        {"k": "erro", "pergunta": "O modelo deveria ser carregado uma vez e reaproveitado em todos os cliques. Em qual linha está o erro?",
         "codigo": c('''
            cargas = 0
            cache = {}

            def carregar_modelo(chave):
                global cargas
                if chave not in cache:
                    cargas += 1
                    cache[chave] = "modelo"
                return cache[chave]

            for clique in range(3):
                modelo = carregar_modelo(f"modelo-{clique}")
            print(cargas)
         '''),
         "linha": 12, "correcao": '    modelo = carregar_modelo("modelo")', "saida": "1",
         "passos": ["Na linha 12, cada clique usa uma chave nova: 3 cargas.",
                    "Use uma chave fixa.",
                    "Sai <code>1</code>."],
         "x": "Com uma chave diferente a cada clique, o cache nunca acerta e o modelo é recarregado sempre. A chave do cache precisa ser estável."},
        {"k": "conceito", "pergunta": "Onde publicar de graça uma demo Gradio?",
         "opcoes": ["No Hugging Face Spaces", "No README do GitHub, como texto", "Num pen drive", "Só no seu computador"],
         "correta": 0,
         "porques": ["", "README não roda a demo.", "Pen drive não publica.", "No seu computador ninguém mais acessa."],
         "passos": ["O Hugging Face Spaces hospeda demos Gradio de graça.",
                    "Qualquer pessoa testa pelo link."],
         "x": "Um link para testar a demo vale mais que qualquer print no portfólio."},
        {"k": "conceito", "pergunta": "Onde guardar a chave de API numa demo publicada no Spaces?",
         "opcoes": ["Nos secrets do Space, lida como variável de ambiente", "No código do app.py", "No README", "Num comentário do código"],
         "correta": 0,
         "porques": ["", "O código de um Space público é visível.", "O README é público.", "Comentário também é código público."],
         "passos": ["O código é público.",
                    "Os secrets do Space ficam escondidos e chegam como variável de ambiente."],
         "x": "O código de um Space público fica visível para todos. Os secrets, não."},
    ],

    # ------------------------------------------------------------------ Front-end
    "Front-end básico (HTML e JS)": [
        {"k": "saida", "pergunta": "Escapando uma resposta do modelo antes de pô-la na página (o mesmo efeito de usar <code>textContent</code>). O que aparece?",
         "codigo": c('''
            import html
            resposta = "<b>oi</b>"
            seguro = html.escape(resposta)
            print(seguro.count("&"), "<" in seguro)
         '''),
         "opcoes": ["4 False", "0 True", "2 False", "4 True"],
         "correta": 0,
         "porques": ["", "O escape troca os sinais por entidades.", "Os quatro sinais de menor e maior viram entidades.", "Depois do escape, não sobra nenhum sinal de menor."],
         "passos": ["Os 4 sinais de menor e maior viram entidades que começam com &amp;.",
                    "São 4 &amp;.",
                    "Não sobra \"&lt;\": <code>4 False</code>."],
         "x": "Depois de escapar, os sinais de menor e maior viram entidades (&amp;lt; e &amp;gt;), e o navegador mostra o texto em vez de interpretá-lo. Com <code>innerHTML</code>, uma resposta maliciosa poderia rodar código na página."},
        {"k": "saida", "pergunta": "No navegador, <code>fetch</code> manda o corpo como texto JSON (JSON.stringify) e lê a resposta com <code>res.json()</code>. Imitando em Python, o que aparece?",
         "codigo": c('''
            import json
            corpo = json.dumps({"pergunta": "Qual o prazo?"})
            resposta_texto = '{"resposta": "30 dias", "fontes": [1]}'
            dados = json.loads(resposta_texto)
            print(type(corpo).__name__, dados["resposta"], len(dados["fontes"]))
         '''),
         "opcoes": ["str 30 dias 1", "dict 30 dias 1", "str 30 dias 0", "str None 1"],
         "correta": 0,
         "porques": ["", "<code>dumps</code> devolve texto (str).", "A lista de fontes tem 1 item.", "A resposta é \"30 dias\"."],
         "passos": ["dumps transforma o objeto em texto: str.",
                    "loads transforma o texto em objeto.",
                    "Sai <code>str 30 dias 1</code>."],
         "x": "Pela rede só passa texto: o objeto vira JSON na ida e volta a ser objeto na chegada."},
        {"k": "saida", "pergunta": "CORS: o servidor diz de quais origens aceita chamadas feitas por páginas. Para duas páginas chamando a API, o que aparece?",
         "codigo": c('''
            permitidas = {"https://meusite.exemplo"}
            for origem in ["https://meusite.exemplo", "https://outro.exemplo"]:
                print(origem, "liberado" if origem in permitidas else "bloqueado pelo navegador")
         '''),
         "opcoes": ["https://meusite.exemplo liberado\nhttps://outro.exemplo bloqueado pelo navegador", "https://meusite.exemplo liberado\nhttps://outro.exemplo liberado", "https://meusite.exemplo bloqueado pelo navegador\nhttps://outro.exemplo liberado", "https://meusite.exemplo bloqueado pelo navegador\nhttps://outro.exemplo bloqueado pelo navegador"],
         "correta": 0,
         "porques": ["", "A outra origem não está na lista.", "Está invertido.", "O seu site está na lista."],
         "passos": ["meusite.exemplo está na lista: liberado.",
                    "outro.exemplo não: bloqueado.",
                    "Uma linha por origem."],
         "x": "O CORS se resolve no servidor (no FastAPI, com o CORSMiddleware e a lista de origens), e não no JavaScript da página."},
        {"k": "saida", "pergunta": "No fetch, <code>res.ok</code> é verdadeiro para os códigos de 200 a 299. Para quatro respostas, o que aparece?",
         "codigo": c('''
            def ok(status):
                return 200 <= status < 300

            print([ok(s) for s in [200, 201, 404, 500]])
         '''),
         "opcoes": ["[True, True, False, False]", "[True, False, False, False]", "[True, True, True, False]", "[True, True, True, True]"],
         "correta": 0,
         "porques": ["", "201 também é sucesso.", "404 é erro.", "404 e 500 são erros."],
         "passos": ["200 e 201 estão entre 200 e 299.",
                    "404 e 500 não.",
                    "Sai <code>[True, True, False, False]</code>."],
         "x": "O fetch não dá erro com 404 ou 500: só falha se a rede cair. Confira <code>res.ok</code> e mostre uma mensagem de erro na página."},
        {"k": "lacuna", "pergunta": "Na ida, o objeto vira texto JSON (no JavaScript, JSON.stringify). Complete o equivalente em Python.",
         "codigo": c('''
            import json
            print(json.____({"area": 70}))
         '''),
         "opcoes": ["dumps", "loads", "dump", "load"], "correta": 0, "saida": '{"area": 70}',
         "porques": ["", "<code>loads</code> lê texto, e não dicionário: TypeError.", "<code>dump</code> precisa de um arquivo: TypeError.", "<code>load</code> lê de arquivo: AttributeError."],
         "passos": ["<code>dumps</code> transforma o dicionário em texto JSON.",
                    "Com aspas duplas.",
                    "Sai <code>{\"area\": 70}</code>."],
         "x": "No fetch: <code>body: JSON.stringify(dados)</code>, com o cabeçalho <code>Content-Type: application/json</code>."},
        {"k": "lacuna", "pergunta": "Só as respostas de 200 a 299 são sucesso. Complete a checagem.",
         "codigo": c('''
            status = 404
            mensagem = "ok" if 200 <= status ____ 300 else "erro: tente de novo"
            print(mensagem)
         '''),
         "opcoes": ["<", ">", ">=", "!="], "correta": 0, "saida": "erro: tente de novo",
         "porques": ["", "404 &gt; 300 é True: diria ok.", "404 &gt;= 300 é True.", "404 != 300 é True."],
         "passos": ["Sucesso é de 200 a 299.",
                    "404 &lt; 300 é False.",
                    "Sai <code>erro: tente de novo</code>."],
         "x": "Mostre o erro na página, em vez de deixar a pessoa esperando: o fetch não avisa sozinho quando o servidor responde 404 ou 500."},
        {"k": "erro", "pergunta": "A chave da API do LLM nunca deveria aparecer no JavaScript da página. Em qual linha está o erro?",
         "codigo": c('''
            pagina_js = 'fetch("/api/perguntar", {method: "POST", headers: {"Authorization": "Bearer sk-123"}})'
            print("sk-" not in pagina_js)
         '''),
         "linha": 1, "correcao": "pagina_js = 'fetch(\"/api/perguntar\", {method: \"POST\"})'", "saida": "True",
         "passos": ["Na linha 1, a chave está no JavaScript da página.",
                    "A página chama o seu servidor, sem a chave.",
                    "Sem \"sk-\": <code>True</code>."],
         "x": "Tudo o que vai para o navegador pode ser lido por qualquer pessoa (basta abrir as ferramentas do desenvolvedor). A página chama o seu servidor; o servidor guarda a chave e chama o LLM."},
        {"k": "erro", "pergunta": "Com o servidor respondendo 500, a página deveria mostrar uma mensagem amigável, e não quebrar. Em qual linha está o erro?",
         "codigo": c('''
            respostas = {"/api/ok": (200, {"resposta": "30 dias"}), "/api/quebrada": (500, {"erro": "falhou"})}

            def buscar(url):
                status, dados = respostas[url]
                return dados["resposta"]

            print(buscar("/api/quebrada"))
         '''),
         "linha": 5, "correcao": '    return dados["resposta"] if 200 <= status < 300 else "Não foi possível responder agora."', "saida": "Não foi possível responder agora.",
         "passos": ["Na linha 5, com erro 500, não há \"resposta\": KeyError.",
                    "Confira o status antes.",
                    "Sai <code>Não foi possível responder agora.</code>."],
         "x": "Confira o status antes de ler os dados. Uma mensagem clara (e um botão de tentar de novo) vale mais que uma tela em branco."},
        {"k": "conceito", "pergunta": "Qual a função do JavaScript na página?",
         "opcoes": ["Dar comportamento: reagir a cliques, chamar a API e atualizar a página", "Definir a estrutura do conteúdo", "Definir as cores e a fonte", "Guardar os dados no servidor"],
         "correta": 0,
         "porques": ["", "Estrutura é o HTML.", "Cores e fonte são o CSS.", "Guardar no servidor é o back-end."],
         "passos": ["HTML estrutura, CSS veste.",
                    "JavaScript dá comportamento: cliques, chamadas e atualizações."],
         "x": "HTML estrutura, CSS veste, JavaScript age."},
        {"k": "conceito", "pergunta": "Por que usar <code>textContent</code>, e não <code>innerHTML</code>, para mostrar a resposta?",
         "codigo": c('''
            const res = await fetch("/api/perguntar", {
              method: "POST",
              headers: {"Content-Type": "application/json"},
              body: JSON.stringify({pergunta: campo.value}),
            });
            const dados = await res.json();
            saida.textContent = dados.resposta;
         '''),
         "opcoes": ["textContent mostra o texto como texto; innerHTML interpretaria o HTML vindo do modelo, que pode conter código malicioso", "textContent é mais colorido", "innerHTML não existe", "Não há diferença"],
         "correta": 0,
         "porques": ["", "Não tem relação com cor.", "innerHTML existe.", "Há diferença de segurança."],
         "passos": ["textContent mostra como texto.",
                    "innerHTML interpretaria HTML, que pode trazer código malicioso."],
         "x": "A resposta de um LLM é conteúdo não confiável: pode trazer HTML injetado por um documento malicioso."},
    ],

    # ------------------------------------------------------------------ Autenticação
    "Autenticação e limites de uso": [
        {"k": "saida", "pergunta": "Senhas são guardadas como hash (com sal), nunca como texto. Conferindo a senha certa e uma errada, o que aparece?",
         "codigo": c('''
            import hashlib
            import hmac

            def gerar_hash(senha, sal):
                return hashlib.pbkdf2_hmac("sha256", senha.encode(), sal, 100_000).hex()

            sal = b"sal-fixo-so-no-exemplo"
            guardado = gerar_hash("minha senha", sal)
            print(hmac.compare_digest(gerar_hash("minha senha", sal), guardado), hmac.compare_digest(gerar_hash("outra", sal), guardado), "minha senha" in guardado)
         '''),
         "opcoes": ["True False False", "True True False", "False False True", "True False True"],
         "correta": 0,
         "porques": ["", "Senha errada dá outro hash.", "A senha certa bate; e o hash não contém a senha.", "O hash não contém a senha em texto."],
         "passos": ["Senha certa: mesmo hash, True.",
                    "Senha errada: hash diferente, False.",
                    "O hash não contém o texto: False."],
         "x": "Para conferir, calcula-se o hash da senha digitada e compara-se com o guardado. Se o banco vazar, as senhas não aparecem. Na prática, use bcrypt ou argon2, com um sal aleatório por usuário."},
        {"k": "saida", "pergunta": "Balde de fichas: até 5 pedidos de uma vez, e o balde se enche com 1 ficha por segundo. Numa rajada de 7 pedidos, e depois de 2 segundos, o que aparece?",
         "codigo": c('''
            capacidade, por_segundo = 5, 1.0
            fichas, ultimo = 5.0, 0.0

            def permitir(agora):
                global fichas, ultimo
                fichas = min(capacidade, fichas + (agora - ultimo) * por_segundo)
                ultimo = agora
                if fichas >= 1:
                    fichas -= 1
                    return True
                return False

            rajada = [permitir(0.0) for _ in range(7)]
            print(rajada, permitir(2.0))
         '''),
         "opcoes": ["[True, True, True, True, True, False, False] True", "[True, True, True, True, True, True, True] True", "[True, True, True, True, True, False, False] False", "[True, False, False, False, False, False, False] True"],
         "correta": 0,
         "porques": ["", "O balde tem 5 fichas: o 6º e o 7º não passam.", "Depois de 2 s, o balde tem 2 fichas.", "Os 5 primeiros passam."],
         "passos": ["5 fichas: os 5 primeiros passam, os outros 2 não.",
                    "Em 2 s, entram 2 fichas.",
                    "O próximo passa: True."],
         "x": "O balde permite rajadas curtas e limita a média. Quem passa do limite recebe 429 (Too Many Requests), de preferência com o cabeçalho Retry-After."},
        {"k": "saida", "pergunta": "Primeiro: quem é você (autenticação)? Depois: você pode fazer isso (autorização)? Para três pedidos de apagar, que códigos voltam?",
         "codigo": c('''
            usuarios = {"tok-ana": {"nome": "ana", "papel": "leitor"}, "tok-bia": {"nome": "bia", "papel": "admin"}}

            def pode_apagar(token):
                usuario = usuarios.get(token)
                if usuario is None:
                    return 401
                return 200 if usuario["papel"] == "admin" else 403

            print(pode_apagar("tok-x"), pode_apagar("tok-ana"), pode_apagar("tok-bia"))
         '''),
         "opcoes": ["401 403 200", "403 401 200", "401 401 200", "200 200 200"],
         "correta": 0,
         "porques": ["", "Token desconhecido é 401; leitor é 403.", "A ana é conhecida: 403.", "Só a admin pode."],
         "passos": ["tok-x: desconhecido, 401.",
                    "tok-ana: leitor, 403.",
                    "tok-bia: admin, 200."],
         "x": "401: não sei quem você é. 403: sei quem você é, mas você não pode. Autenticação é quem; autorização é o quê; limite de uso é quanto."},
        {"k": "saida", "pergunta": "Tokens têm validade. Conferindo o mesmo token em três momentos, o que aparece?",
         "codigo": c('''
            token = {"usuario": "ana", "expira_em": 1_000}
            for agora in [900, 1_000, 1_100]:
                print(agora, "válido" if agora < token["expira_em"] else "expirado")
         '''),
         "opcoes": ["900 válido\n1000 expirado\n1100 expirado", "900 válido\n1000 válido\n1100 expirado", "900 válido\n1000 válido\n1100 válido", "900 expirado\n1000 expirado\n1100 expirado"],
         "correta": 0,
         "porques": ["", "Em 1000, <code>1000 &lt; 1000</code> é False: expirado.", "Em 1100, expirou.", "Em 900, ainda vale."],
         "passos": ["900 &lt; 1000: válido.",
                    "1000 &lt; 1000 é False: expirado.",
                    "1100: expirado."],
         "x": "Validade curta limita o estrago de um token vazado. Tokens assinados (como o JWT) não podem ser alterados sem que a assinatura denuncie."},
        {"k": "lacuna", "pergunta": "Para comparar hashes e tokens, use a comparação que leva sempre o mesmo tempo. Complete.",
         "codigo": c('''
            import hmac
            print(hmac.____("abc", "abc"), hmac.compare_digest("abc", "abd"))
         '''),
         "opcoes": ["compare_digest", "new", "digest", "HMAC"], "correta": 0, "saida": "True False",
         "porques": ["", "<code>hmac.new</code> exige a chave em bytes: TypeError.", "<code>hmac.digest</code> exige 3 argumentos: TypeError.", "<code>hmac.HMAC</code> exige a chave em bytes: TypeError."],
         "passos": ["<code>compare_digest</code> compara em tempo constante.",
                    "\"abc\" e \"abc\": True.",
                    "\"abc\" e \"abd\": False."],
         "x": "Uma comparação comum para no primeiro caractere diferente, e o tempo de resposta pode vazar informação. <code>compare_digest</code> evita isso."},
        {"k": "lacuna", "pergunta": "Qual código HTTP indica que o limite de uso foi excedido? Complete.",
         "codigo": c('''
            codigos = {401: "não autenticado", 403: "sem permissão", 429: "limite de uso excedido"}
            print(codigos[____])
         '''),
         "opcoes": ["429", "401", "403", "500"], "correta": 0, "saida": "limite de uso excedido",
         "porques": ["", "401 é não autenticado.", "403 é sem permissão.", "500 não está no dicionário: KeyError."],
         "passos": ["Limite excedido é 429.",
                    "codigos[429].",
                    "Sai <code>limite de uso excedido</code>."],
         "x": "429 Too Many Requests. Junto, mande o Retry-After, dizendo em quantos segundos tentar de novo."},
        {"k": "erro", "pergunta": "O banco nunca deveria guardar a senha como texto. Em qual linha está o erro?",
         "codigo": c('''
            import hashlib
            banco = {}

            def cadastrar(usuario, senha):
                banco[usuario] = senha

            cadastrar("ana", "minha senha")
            print("minha senha" in banco.values())
         '''),
         "linha": 5, "correcao": "    banco[usuario] = hashlib.sha256(senha.encode()).hexdigest()", "saida": "False",
         "passos": ["Na linha 5, a senha vai em texto para o banco.",
                    "Guarde o hash.",
                    "Sai <code>False</code>."],
         "x": "Se o banco vazar, as senhas em texto vazam junto (e muita gente repete senha). Guarde só o hash, de preferência com bcrypt ou argon2 e um sal por usuário."},
        {"k": "erro", "pergunta": "Um pedido sem login deveria receber 401 (não autenticado). Em qual linha está o erro?",
         "codigo": c('''
            def checar(usuario, papel_exigido):
                if usuario is None:
                    return 403
                return 200 if usuario["papel"] == papel_exigido else 403

            print(checar(None, "admin"))
         '''),
         "linha": 3, "correcao": "        return 401", "saida": "401",
         "passos": ["Na linha 3, sem login devolve 403.",
                    "Sem login é 401.",
                    "Sai <code>401</code>."],
         "x": "401 pede para a pessoa se identificar; 403 diz que, mesmo identificada, ela não pode. Códigos certos ajudam o front-end a mostrar a mensagem certa."},
        {"k": "conceito", "pergunta": "Autorização responde:",
         "opcoes": ["O que esta pessoa pode fazer", "Quem é esta pessoa", "Quantos pedidos ela fez", "Qual é a senha dela"],
         "correta": 0,
         "porques": ["", "Quem é: autenticação.", "Quanto: limite de uso.", "A senha não é perguntada assim."],
         "passos": ["Autenticação diz quem é.",
                    "Autorização diz o que pode fazer."],
         "x": "Quem é: autenticação. O que pode: autorização. Quanto pode: limite de uso."},
        {"k": "conceito", "pergunta": "Num produto com LLM, por que limitar também os tokens por usuário, e não só o número de pedidos?",
         "opcoes": ["Um pedido pode custar 100 vezes mais que outro; a cota de tokens protege o orçamento contra abusos", "Porque os pedidos não podem ser contados", "Para deixar o modelo mais rápido", "Não faz sentido"],
         "correta": 0,
         "porques": ["", "Pedidos podem ser contados.", "Não acelera o modelo.", "Faz sentido: o custo varia muito."],
         "passos": ["O custo depende dos tokens.",
                    "Um pedido enorme pode custar como cem pequenos."],
         "x": "Um único usuário colando documentos enormes pode gastar o orçamento do mês. A cota de tokens fecha essa porta."},
    ],

    # ------------------------------------------------------------------ Observabilidade
    "Observabilidade de LLMs": [
        {"k": "saida", "pergunta": "O rastro (trace) de um pedido, com uma etapa (span) para cada passo. Quanto tempo levou ao todo, e qual etapa mais pesou?",
         "codigo": c('''
            rastro = [
                {"span": "buscar trechos", "ms": 120},
                {"span": "rerank", "ms": 230},
                {"span": "chamar LLM", "ms": 1850, "tokens": 1200},
            ]
            total = sum(s["ms"] for s in rastro)
            mais_lento = max(rastro, key=lambda s: s["ms"])["span"]
            print(total, mais_lento)
         '''),
         "opcoes": ["2200 chamar LLM", "1850 chamar LLM", "2200 rerank", "120 buscar trechos"],
         "correta": 0,
         "porques": ["", "1850 é só o LLM.", "O rerank leva 230; o LLM, 1850.", "120 é só a busca."],
         "passos": ["Soma: 120 + 230 + 1850 = 2200.",
                    "O maior: chamar LLM.",
                    "Sai <code>2200 chamar LLM</code>."],
         "x": "Com os spans, a lentidão deixa de ser um mistério: aqui, 84% do tempo é o LLM. Otimizar a busca não adiantaria."},
        {"k": "saida", "pergunta": "Latências de 100 pedidos: 90 rápidos e 10 lentos. Média, mediana (p50) e p95, em ms. O que aparece?",
         "codigo": c('''
            import numpy as np
            latencias = [800] * 90 + [6000] * 10      # ms
            print(int(np.mean(latencias)), int(np.percentile(latencias, 50)), int(np.percentile(latencias, 95)))
         '''),
         "opcoes": ["1320 800 6000", "800 800 800", "1320 1320 1320", "6000 800 1320"],
         "correta": 0,
         "porques": ["", "A média sobe com os lentos: 1320.", "A mediana é 800.", "A média é 1320 e o p95, 6000."],
         "passos": ["Média: (72.000 + 60.000) / 100 = 1320.",
                    "Mediana: 800.",
                    "p95: cai nos lentos, 6000."],
         "x": "A média esconde o problema, e a mediana nem o vê; o p95 mostra que 1 em cada 20 pessoas espera 6 segundos. Por isso se acompanha o p95."},
        {"k": "saida", "pergunta": "Registrando os tokens de cada chamada, dá para saber o custo de cada pedido. O que aparece?",
         "codigo": c('''
            chamadas = [{"entrada": 1000, "saida": 200}, {"entrada": 3000, "saida": 500}]
            preco_in, preco_out = 1.0, 4.0     # reais por milhão de tokens (exemplo)
            custos = [round((c["entrada"] * preco_in + c["saida"] * preco_out) / 1e6, 4) for c in chamadas]
            print(custos, round(sum(custos), 4))
         '''),
         "opcoes": ["[0.0018, 0.005] 0.0068", "[0.0012, 0.0035] 0.0047", "[0.0018, 0.005] 0.005", "[1800, 5000] 6800"],
         "correta": 0,
         "porques": ["", "A saída custa 4: 200 × 4 = 800.", "A soma é 0.0068.", "Faltou dividir por 1e6."],
         "passos": ["1ª: (1000 + 800) / 1e6 = 0.0018.",
                    "2ª: (3000 + 2000) / 1e6 = 0.005.",
                    "Soma: 0.0068."],
         "x": "Custo por pedido (e por usuário, por funcionalidade) mostra onde está o dinheiro. Sem registrar os tokens, você só descobre na fatura."},
        {"k": "saida", "pergunta": "Respostas marcadas como ruins pelos usuários viram casos novos no conjunto de avaliação. O que aparece?",
         "codigo": c('''
            registros = [
                {"id": 1, "pergunta": "prazo de troca?", "feedback": "bom"},
                {"id": 2, "pergunta": "frete para Manaus?", "feedback": "ruim"},
                {"id": 3, "pergunta": "parcelamento?", "feedback": "ruim"},
            ]
            novos_casos = [r["pergunta"] for r in registros if r["feedback"] == "ruim"]
            print(novos_casos)
         '''),
         "opcoes": ["['frete para Manaus?', 'parcelamento?']", "['prazo de troca?']", "[]", "['prazo de troca?', 'frete para Manaus?', 'parcelamento?']"],
         "correta": 0,
         "porques": ["", "Essa teve feedback bom.", "Duas tiveram feedback ruim.", "Só as ruins entram."],
         "passos": ["Feedback ruim: ids 2 e 3.",
                    "As perguntas deles viram casos.",
                    "Sai a lista com as duas."],
         "x": "Falhas reais são os melhores testes: entram no eval com a resposta certa, e cada mudança futura precisa passar por elas."},
        {"k": "lacuna", "pergunta": "Complete para calcular o p95 da latência.",
         "codigo": c('''
            import numpy as np
            latencias = [100] * 94 + [5000] * 6
            print(int(np.percentile(latencias, ____)))
         '''),
         "opcoes": ["95", "50", "0", "90"], "correta": 0, "saida": "5000",
         "porques": ["", "A mediana é 100.", "O mínimo é 100.", "O p90 ainda é 100."],
         "passos": ["94 pedidos de 100 ms e 6 de 5000.",
                    "O p95 cai nos lentos.",
                    "Sai <code>5000</code>."],
         "x": "O p95 é o valor abaixo do qual ficam 95% dos pedidos. Alertas no p95 pegam lentidões que a média esconde."},
        {"k": "lacuna", "pergunta": "A duração de um span é o fim menos o início. Complete (em milissegundos).",
         "codigo": c('''
            inicio, fim = 10.250, 12.100       # segundos
            print(round((fim ____ inicio) * 1000), "ms")
         '''),
         "opcoes": ["-", "+", "*", "/"], "correta": 0, "saida": "1850 ms",
         "porques": ["", "Somar dá 22.35 s.", "Multiplicar não é duração.", "Dividir não é duração."],
         "passos": ["12.100 − 10.250 = 1.850 s.",
                    "× 1000.",
                    "Sai <code>1850 ms</code>."],
         "x": "Ferramentas de observabilidade (como o OpenTelemetry e as feitas para LLMs) medem isso sozinhas, em cada etapa."},
        {"k": "erro", "pergunta": "O alerta deveria disparar quando os 5% mais lentos passam de 3 segundos. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            latencias = [800] * 90 + [6000] * 10
            alerta = np.mean(latencias) > 3000
            print(bool(alerta))
         '''),
         "linha": 3, "correcao": "alerta = np.percentile(latencias, 95) > 3000", "saida": "True",
         "passos": ["Na linha 3, a média é 1320: o alerta não dispara.",
                    "Use o p95: 6000.",
                    "6000 &gt; 3000: <code>True</code>."],
         "x": "A média ficou em 1,3 s e o alerta não disparou, mas 10% das pessoas esperam 6 s. Alerte pelo p95 (ou pelo p99)."},
        {"k": "erro", "pergunta": "O rastro guarda o prompt, mas não deveria guardar dados pessoais. Em qual linha está o erro?",
         "codigo": c('''
            import re
            prompt = "Cliente Ana, CPF 123.456.789-00, pergunta sobre o boleto."
            span = {"etapa": "chamar LLM", "prompt": prompt}
            print("123.456.789-00" in span["prompt"])
         '''),
         "linha": 3, "correcao": 'span = {"etapa": "chamar LLM", "prompt": re.sub(r"\\d{3}\\.\\d{3}\\.\\d{3}-\\d{2}", "[CPF]", prompt)}', "saida": "False",
         "passos": ["Na linha 3, o prompt vai com o CPF.",
                    "Mascare antes de registrar.",
                    "Sem o CPF: <code>False</code>."],
         "x": "Rastros são ótimos para depurar e péssimos para guardar CPF. Mascare antes de registrar, e defina por quanto tempo os rastros ficam guardados."},
        {"k": "conceito", "pergunta": "O que é um span?",
         "opcoes": ["Uma etapa medida dentro de um rastro (busca, rerank, chamada ao LLM), com início, fim e detalhes", "Um tipo de token", "Um erro de rede", "Um modelo pequeno"],
         "correta": 0,
         "porques": ["", "Não é token.", "Não é erro.", "Não é modelo."],
         "passos": ["Um span mede uma etapa: início, fim e detalhes.",
                    "Vários spans formam o rastro de um pedido."],
         "x": "O rastro junta os spans de um pedido: dá para ver o caminho inteiro e onde o tempo (e o dinheiro) foi gasto."},
        {"k": "conceito", "pergunta": "Quais métricas acompanhar num sistema com LLM?",
         "opcoes": ["Custo, latência (p95), taxa de erros e o feedback dos usuários", "Só o número de usuários", "Só o uso de CPU", "Só o tamanho do prompt"],
         "correta": 0,
         "porques": ["", "Usuários não dizem se funciona.", "CPU não mede o LLM.", "Tamanho do prompt é só uma parte."],
         "passos": ["Custo, latência e erros dizem se o sistema está bem.",
                    "O feedback diz se está ajudando."],
         "x": "As técnicas dizem se o sistema está de pé; o feedback diz se ele está ajudando."},
    ],

    # ------------------------------------------------------------------ Currículo
    "Currículo e entrevistas técnicas": [
        {"k": "saida", "pergunta": "Procurando números nas linhas do currículo. O que aparece?",
         "codigo": c('''
            import re
            linhas = ["Responsável por modelos de ML", "Reduzi o erro de previsão de demanda em 23% com XGBoost", "Trabalhei com Python"]
            print([bool(re.search(r"\\d", l)) for l in linhas])
         '''),
         "opcoes": ["[False, True, False]", "[True, True, True]", "[False, False, False]", "[True, False, True]"],
         "correta": 0,
         "porques": ["", "Só a segunda tem número.", "A segunda tem número (23%).", "Está invertido."],
         "passos": ["\"Responsável…\": sem número.",
                    "\"Reduzi… 23%\": tem número.",
                    "\"Trabalhei…\": sem número."],
         "x": "Uma boa linha tem ação + resultado medido + como: \"Reduzi o erro em 23% com XGBoost\". \"Responsável por\" descreve um cargo, não um resultado."},
        {"k": "saida", "pergunta": "Uma história no método STAR. O que aparece?",
         "codigo": c('''
            historia = {"Situação": "previsões manuais erravam 30%", "Tarefa": "automatizar a previsão", "Ação": "criei um modelo com dados de vendas e clima", "Resultado": "erro caiu para 18%"}
            print("".join(k[0] for k in historia), historia["Resultado"])
         '''),
         "opcoes": ["STAR erro caiu para 18%", "STAR previsões manuais erravam 30%", "SATR erro caiu para 18%", "STAR criei um modelo com dados de vendas e clima"],
         "correta": 0,
         "porques": ["", "O print mostra o resultado, e não a situação.", "A ordem das chaves é S, T, A, R.", "O print mostra o resultado, e não a ação."],
         "passos": ["As iniciais das chaves: S, T, A, R.",
                    "O resultado: \"erro caiu para 18%\".",
                    "Sai <code>STAR erro caiu para 18%</code>."],
         "x": "Situação, Tarefa, Ação e Resultado: uma estrutura que mantém a resposta curta e termina no que importa, o resultado."},
        {"k": "lacuna", "pergunta": "No currículo, as experiências vêm da mais recente para a mais antiga. Complete.",
         "codigo": c('''
            experiencias = [("2021", "estágio"), ("2024", "cientista de dados"), ("2023", "analista")]
            print([cargo for _, cargo in sorted(experiencias, reverse=____)])
         '''),
         "opcoes": ["True", "False", "None", "0"], "correta": 0, "saida": "['cientista de dados', 'analista', 'estágio']",
         "porques": ["", "False deixa do mais antigo ao mais recente.", "None funciona como False.", "0 funciona como False."],
         "passos": ["Ordenando pelos anos.",
                    "<code>reverse=True</code>: 2024, 2023, 2021.",
                    "Sai <code>['cientista de dados', 'analista', 'estágio']</code>."],
         "x": "Quem lê começa pelo que você faz hoje. A ordem cronológica inversa é o padrão esperado."},
        {"k": "conceito", "pergunta": "Uma boa linha de currículo tem:",
         "opcoes": ["Uma ação, um resultado com número e como você chegou lá", "Só a lista de tecnologias", "Adjetivos como \"proativo\"", "A descrição do cargo copiada da vaga"],
         "correta": 0,
         "porques": ["", "Tecnologias sozinhas não dizem o que você fez.", "Adjetivos não provam nada.", "Copiar a vaga não mostra você."],
         "passos": ["Diga o que fez.",
                    "Mostre o resultado com número e como chegou lá."],
         "x": "Resultado com número é o que diferencia quem fez de quem só estava lá."},
        {"k": "conceito", "pergunta": "Quantas páginas deve ter o currículo de quem está começando?",
         "opcoes": ["Uma", "Três", "Cinco", "Quanto mais, melhor"],
         "correta": 0,
         "porques": ["", "Três é demais para quem começa.", "Cinco é demais.", "Mais páginas diluem o que importa."],
         "passos": ["O recrutador lê em menos de um minuto.",
                    "Uma página obriga a escolher o essencial."],
         "x": "Uma página obriga a escolher o que importa, e o recrutador lê em menos de um minuto."},
        {"k": "conceito", "pergunta": "Num estudo de caso de ML na entrevista, comece por:",
         "opcoes": ["Entender o problema de negócio e como medir o sucesso, antes de falar de modelos", "Dizer qual modelo usaria", "Escrever código", "Falar das suas certificações"],
         "correta": 0,
         "porques": ["", "Escolher o modelo antes de entender o problema é o erro clássico.", "Código vem depois.", "Certificações não resolvem o caso."],
         "passos": ["Pergunte qual é o problema e como medir o sucesso.",
                    "O modelo sai disso."],
         "x": "Perguntas de esclarecimento mostram método: quem usa a previsão, que erro custa mais caro, que dados existem."},
        {"k": "conceito", "pergunta": "Você não sabe a resposta de uma pergunta técnica. O que fazer?",
         "opcoes": ["Dizer o que sabe, raciocinar em voz alta sobre como descobriria e ser honesto sobre o limite", "Inventar uma resposta confiante", "Ficar em silêncio", "Mudar de assunto"],
         "correta": 0,
         "porques": ["", "Inventar é o que mais pesa contra.", "Silêncio não mostra raciocínio.", "Mudar de assunto também não."],
         "passos": ["Diga o que sabe.",
                    "Mostre como descobriria o resto."],
         "x": "Entrevistadores avaliam o raciocínio, não só a resposta. Inventar é o que mais pesa contra."},
        {"k": "conceito", "pergunta": "Para quais etapas técnicas se preparar em vagas de IA?",
         "opcoes": ["Programação (Python), SQL, fundamentos de ML e desenho de sistemas", "Só perguntas de personalidade", "Só matemática avançada", "Só o seu projeto favorito"],
         "correta": 0,
         "porques": ["", "Há etapas técnicas.", "Matemática avançada é só uma parte.", "Um projeto só não cobre tudo."],
         "passos": ["Vagas de IA cobram Python, SQL e ML.",
                    "E, cada vez mais, desenho de sistemas."],
         "x": "E conte os seus projetos com o método STAR: é quase certo que vão perguntar."},
        {"k": "conceito", "pergunta": "Como adaptar o currículo para uma vaga?",
         "opcoes": ["Destacar os projetos e as palavras-chave que combinam com a vaga, sem inventar nada", "Copiar a descrição da vaga inteira", "Mandar o mesmo currículo para todas", "Acrescentar tecnologias que você nunca usou"],
         "correta": 0,
         "porques": ["", "Copiar a vaga não mostra você.", "O mesmo para todas ignora a vaga.", "Inventar aparece na entrevista."],
         "passos": ["Escolha o que mostrar primeiro para cada vaga.",
                    "Sem inventar nada."],
         "x": "Adaptar é escolher o que mostrar primeiro; inventar aparece na primeira pergunta técnica."},
        {"k": "conceito", "pergunta": "No fim da entrevista, perguntam se você tem perguntas. O que fazer?",
         "opcoes": ["Fazer 1 ou 2 perguntas sobre o time, os desafios e como medem o sucesso", "Dizer que não tem nenhuma", "Perguntar só do salário", "Perguntar se passou"],
         "correta": 0,
         "porques": ["", "Não ter perguntas mostra pouco interesse.", "Só o salário passa a mensagem errada.", "Perguntar se passou constrange."],
         "passos": ["Pergunte sobre o time e os desafios.",
                    "Isso mostra interesse e ajuda você a decidir."],
         "x": "Boas perguntas mostram interesse e ajudam você a decidir se a vaga serve."},
    ],

    # ------------------------------------------------------------------ Open source
    "Contribuir com open source": [
        {"k": "saida", "pergunta": "Procurando uma primeira contribuição: issues marcadas como \"good first issue\" e sem ninguém trabalhando nelas. O que aparece?",
         "codigo": c('''
            issues = [
                {"titulo": "Corrigir erro de digitação na documentação", "rotulos": ["good first issue", "docs"], "responsavel": None},
                {"titulo": "Reescrever o otimizador", "rotulos": ["enhancement"], "responsavel": None},
                {"titulo": "Exemplo novo no tutorial", "rotulos": ["good first issue"], "responsavel": "maria"},
            ]
            livres = [i["titulo"] for i in issues if "good first issue" in i["rotulos"] and i["responsavel"] is None]
            print(livres)
         '''),
         "opcoes": ["['Corrigir erro de digitação na documentação']", "['Exemplo novo no tutorial']", "['Corrigir erro de digitação na documentação', 'Exemplo novo no tutorial']", "[]"],
         "correta": 0,
         "porques": ["", "Essa já tem responsável (maria).", "A do tutorial tem responsável.", "Uma issue está livre."],
         "passos": ["\"good first issue\": a de documentação e a do tutorial.",
                    "Sem responsável: só a de documentação.",
                    "Sai <code>['Corrigir erro de digitação na documentação']</code>."],
         "x": "Documentação e issues pequenas são o melhor começo: você aprende o fluxo do projeto sem precisar entender tudo. Antes de começar, comente na issue avisando."},
        {"k": "saida", "pergunta": "O fluxo de contribuição, na ordem. O branch vem antes dos commits? E qual é o último passo?",
         "codigo": c('''
            passos = ["fork", "clone", "criar branch", "commit", "push", "abrir PR"]
            print(passos.index("criar branch") < passos.index("commit"), passos[-1])
         '''),
         "opcoes": ["True abrir PR", "False abrir PR", "True push", "False fork"],
         "correta": 0,
         "porques": ["", "O branch (posição 2) vem antes do commit (3).", "O último é abrir PR.", "O branch vem antes; o último é abrir PR."],
         "passos": ["\"criar branch\" na posição 2; \"commit\" na 3: True.",
                    "O último: abrir PR.",
                    "Sai <code>True abrir PR</code>."],
         "x": "Trabalhe num branch próprio, nunca direto na main do fork: assim dá para abrir vários PRs e atualizar cada um sem bagunça."},
        {"k": "saida", "pergunta": "No GitHub, palavras como \"Fixes #1234\" na descrição do PR fecham a issue quando ele é aceito. Esta descrição fecha?",
         "codigo": c('''
            descricao = "Corrige o exemplo do tutorial. Fixes #1234"
            fecha = any(p in descricao for p in ["Fixes #", "Closes #", "Resolves #"])
            print(fecha)
         '''),
         "opcoes": ["True", "False", "None", "Fixes"],
         "correta": 0,
         "porques": ["", "\"Fixes #\" está na descrição.", "<code>any</code> devolve True ou False.", "<code>any</code> devolve um booleano."],
         "passos": ["Procura \"Fixes #\", \"Closes #\" ou \"Resolves #\".",
                    "\"Fixes #1234\" está lá.",
                    "Sai <code>True</code>."],
         "x": "Isso liga o PR à issue: quem revisa entende o contexto, e a issue fecha sozinha quando o PR entra."},
        {"k": "conceito", "pergunta": "Antes de começar a trabalhar numa issue, você deve:",
         "opcoes": ["Ler o guia de contribuição (CONTRIBUTING) e comentar na issue que vai trabalhar nela", "Abrir o PR direto, sem avisar", "Reescrever o projeto inteiro", "Mandar mensagem privada ao mantenedor pedindo prioridade"],
         "correta": 0,
         "porques": ["", "Sem avisar, pode duplicar trabalho.", "Reescrever tudo não é a issue.", "Pedir prioridade em privado é invasivo."],
         "passos": ["O CONTRIBUTING diz as regras do projeto.",
                    "Comentar na issue evita trabalho duplicado."],
         "x": "Assim você não duplica o trabalho de outra pessoa, e o mantenedor pode dizer se a ideia faz sentido."},
        {"k": "conceito", "pergunta": "Uma boa descrição de PR explica:",
         "opcoes": ["O que muda, por que (a issue) e como você testou", "Só \"update\"", "A sua biografia", "Nada: o código fala por si"],
         "correta": 0,
         "porques": ["", "\"update\" não diz nada.", "A biografia não importa.", "O revisor precisa de contexto."],
         "passos": ["O que muda e por quê.",
                    "Como você testou."],
         "x": "Quanto mais fácil de revisar, mais rápido o PR entra."},
        {"k": "conceito", "pergunta": "Como receber uma revisão com críticas?",
         "opcoes": ["Agradecer, perguntar o que não entendeu e ajustar; a revisão é sobre o código, não sobre você", "Discutir até o revisor desistir", "Fechar o PR", "Ignorar"],
         "correta": 0,
         "porques": ["", "Discutir sem fim afasta o revisor.", "Fechar perde o trabalho.", "Ignorar trava o PR."],
         "passos": ["A crítica é sobre o código.",
                    "Agradeça, pergunte e ajuste."],
         "x": "A revisão é aula de graça com quem conhece o projeto."},
        {"k": "conceito", "pergunta": "O mantenedor não responde o seu PR há 5 dias. O que fazer?",
         "opcoes": ["Esperar com paciência; depois de um tempo razoável, deixar um lembrete educado no PR", "Marcar todo mundo do projeto todo dia", "Reclamar nas redes sociais", "Apagar o fork"],
         "correta": 0,
         "porques": ["", "Marcar todo dia incomoda.", "Reclamar em público queima pontes.", "Apagar o fork perde o trabalho."],
         "passos": ["Mantenedores costumam ser voluntários.",
                    "Depois de um tempo, um lembrete educado basta."],
         "x": "Muitos mantenedores são voluntários. Paciência e educação abrem portas."},
        {"k": "conceito", "pergunta": "Antes de abrir o PR, o que conferir?",
         "codigo": c('''
            git checkout -b corrige-exemplo-tutorial
            # ... edições ...
            pytest
            ruff check .
            git commit -m "Fix broken example in the quickstart tutorial"
            git push origin corrige-exemplo-tutorial
         '''),
         "opcoes": ["Que os testes e o linter do projeto passam, e que o commit descreve a mudança", "Que o código ficou o mais longo possível", "Que você mudou o máximo de arquivos", "Nada"],
         "correta": 0,
         "porques": ["", "Código longo não é qualidade.", "Mudar muitos arquivos dificulta a revisão.", "É preciso conferir."],
         "passos": ["Rode os testes e o linter que a CI roda.",
                    "Confira se o commit descreve a mudança."],
         "x": "Um PR que quebra os testes volta na hora. Rodar o mesmo que a CI roda poupa uma rodada de revisão."},
        {"k": "conceito", "pergunta": "Por que começar por documentação?",
         "opcoes": ["É uma contribuição útil e de baixo risco, que ensina como o projeto funciona e como os mantenedores revisam", "Porque código é proibido para iniciantes", "Porque documentação não é revisada", "Não vale a pena"],
         "correta": 0,
         "porques": ["", "Iniciantes podem mexer no código.", "Documentação também é revisada.", "Vale a pena."],
         "passos": ["Documentação tem baixo risco.",
                    "E ensina como o projeto e a revisão funcionam."],
         "x": "Quem está chegando enxerga as partes confusas da documentação melhor que quem já sabe tudo."},
        {"k": "conceito", "pergunta": "O que a contribuição open source acrescenta ao seu perfil?",
         "opcoes": ["Mostra que você trabalha no código de outras pessoas, recebe revisão e se comunica bem", "Substitui a experiência profissional sempre", "Garante emprego", "Nada"],
         "correta": 0,
         "porques": ["", "Não substitui sempre.", "Não garante emprego.", "Acrescenta, sim."],
         "passos": ["Você trabalha no código de outros e recebe revisão.",
                    "São as habilidades do dia a dia de um time."],
         "x": "São justamente as habilidades do dia a dia de um time de engenharia."},
    ],

    # ------------------------------------------------------------------ Artigos
    "Escrever artigos e posts": [
        {"k": "saida", "pergunta": "Estimando o tempo de leitura de um artigo de 1.400 palavras, a 200 palavras por minuto. O que aparece?",
         "codigo": c('''
            palavras = 1_400
            por_minuto = 200
            print(round(palavras / por_minuto), "min de leitura")
         '''),
         "opcoes": ["7 min de leitura", "14 min de leitura", "1 min de leitura", "70 min de leitura"],
         "correta": 0,
         "porques": ["", "14 seria a 100 palavras por minuto.", "1 seria a 1400 por minuto.", "70 seria a 20 por minuto."],
         "passos": ["1400 / 200 = 7.",
                    "Arredondado: 7.",
                    "Sai <code>7 min de leitura</code>."],
         "x": "Artigos técnicos de 5 a 8 minutos costumam ser lidos até o fim. Se passar muito disso, talvez sejam dois artigos."},
        {"k": "saida", "pergunta": "Conferindo se os títulos trazem um resultado concreto (aqui, um número). O que aparece?",
         "codigo": c('''
            titulos = ["Minha jornada em IA", "Como reduzi em 40% o custo de um RAG com cache de prompt"]
            print([any(ch.isdigit() for ch in t) for t in titulos])
         '''),
         "opcoes": ["[False, True]", "[True, True]", "[False, False]", "[True, False]"],
         "correta": 0,
         "porques": ["", "O primeiro não tem número.", "O segundo tem 40.", "Está invertido."],
         "passos": ["\"Minha jornada em IA\": sem dígitos.",
                    "\"…40%…\": tem.",
                    "Sai <code>[False, True]</code>."],
         "x": "Um bom título técnico diz o problema e o resultado: quem tem o mesmo problema clica. \"Minha jornada\" não diz o que a pessoa vai aprender."},
        {"k": "saida", "pergunta": "Reaproveitando o mesmo conteúdo: um post curto e uma thread a partir do artigo. O que aparece?",
         "codigo": c('''
            artigo = {"titulo": "Cache de prompt na prática", "pontos": ["o problema", "a medição", "o resultado: −40%"]}
            post = f'{artigo["titulo"]}: {artigo["pontos"][-1]}. Detalhes no artigo.'
            thread = [f"{i}/{len(artigo['pontos'])} {p}" for i, p in enumerate(artigo["pontos"], 1)]
            print(post, "|", thread[0])
         '''),
         "opcoes": ["Cache de prompt na prática: o resultado: −40%. Detalhes no artigo. | 1/3 o problema", "Cache de prompt na prática: o problema. Detalhes no artigo. | 1/3 o problema", "Cache de prompt na prática | 0/3 o problema", "o resultado: −40% | 3/3 o resultado: −40%"],
         "correta": 0,
         "porques": ["", "O post usa o último ponto, o resultado.", "O post tem o resultado, e a thread começa em 1.", "O post começa pelo título."],
         "passos": ["Post: título + último ponto + \"Detalhes no artigo.\".",
                    "Thread: numerada a partir de 1, de 3.",
                    "O primeiro item: \"1/3 o problema\"."],
         "x": "Escreva uma vez, com cuidado, e adapte: o post leva ao artigo; a thread conta os passos. Cada formato alcança gente diferente."},
        {"k": "conceito", "pergunta": "Um bom título técnico:",
         "opcoes": ["Diz o problema e o resultado, de forma específica", "É vago, para criar mistério", "Usa só palavras da moda", "É o mais curto possível, sem informação"],
         "correta": 0,
         "porques": ["", "Vago não atrai quem tem o problema.", "Palavras da moda não dizem nada.", "Curto sem informação não ajuda."],
         "passos": ["O leitor decide pelo título.",
                    "Problema e resultado dizem se vale ler."],
         "x": "O título é o que decide se alguém vai ler. Específico ganha de genérico."},
        {"k": "conceito", "pergunta": "Por que escrever sobre o que você acabou de aprender?",
         "opcoes": ["Você ainda lembra das dúvidas de quem está começando, e escrever fixa o aprendizado", "Porque ninguém mais escreveu sobre isso", "Para parecer especialista", "Não vale a pena"],
         "correta": 0,
         "porques": ["", "Outras pessoas também escreveram; o seu ângulo é o seu.", "Não é para parecer especialista.", "Vale a pena."],
         "passos": ["Você ainda lembra das dúvidas de quem começa.",
                    "Escrever fixa o que aprendeu."],
         "x": "Quem acabou de aprender explica sem pular os passos que um especialista acha óbvios."},
        {"k": "conceito", "pergunta": "Antes de publicar código num artigo:",
         "opcoes": ["Rodar de novo, do zero, e conferir que não há chaves nem dados privados", "Copiar do notebook sem testar", "Tirar todos os comentários", "Publicar só o print"],
         "correta": 0,
         "porques": ["", "Código sem testar pode não rodar.", "Comentários ajudam.", "Print não pode ser copiado."],
         "passos": ["Rode do zero para garantir que funciona.",
                    "Confira que não há chaves nem dados privados."],
         "x": "Código que não roda tira a credibilidade do artigo inteiro."},
        {"k": "conceito", "pergunta": "Qual estrutura funciona para um artigo técnico curto?",
         "opcoes": ["Gancho, contexto, passos, resultado e lições", "Uma lista de bibliotecas", "Só o código, sem texto", "Uma introdução longa sobre a história da IA"],
         "correta": 0,
         "porques": ["", "Lista de bibliotecas não conta a história.", "Só código não explica.", "Introdução longa afasta."],
         "passos": ["O gancho prende.",
                    "Contexto, passos, resultado e lições levam até o fim."],
         "x": "O gancho segura o leitor; o resultado e as lições são o que ele leva embora."},
        {"k": "conceito", "pergunta": "Sobre o que escrever para ajudar os leitores?",
         "opcoes": ["Um problema real que você resolveu, com o que deu errado e os números do resultado", "Notícias que todo mundo já postou", "Uma lista de 100 ferramentas", "Opiniões sem exemplos"],
         "correta": 0,
         "porques": ["", "Notícias repetidas não acrescentam.", "Listas longas não ensinam.", "Opinião sem exemplo não ajuda."],
         "passos": ["Um problema real que você resolveu.",
                    "Com os erros do caminho e os números."],
         "x": "Os erros no caminho costumam ser a parte mais útil para quem lê."},
        {"k": "conceito", "pergunta": "Você usou IA para ajudar a escrever. O que fazer?",
         "opcoes": ["Revisar tudo, conferir os fatos e o código, e deixar no texto a sua experiência e a sua voz", "Publicar o texto gerado sem ler", "Pedir para a IA inventar resultados", "Copiar o texto de outra pessoa"],
         "correta": 0,
         "porques": ["", "Sem revisar, os erros vão junto.", "Inventar resultados é desonesto.", "Copiar é plágio."],
         "passos": ["Revise e confira os fatos e o código.",
                    "A sua experiência é o que dá valor ao texto."],
         "x": "O que torna o artigo valioso é a sua experiência real; os fatos e números precisam ser seus e verificados."},
        {"k": "conceito", "pergunta": "Onde publicar?",
         "opcoes": ["Onde está o seu público (LinkedIn, um blog, a comunidade), com o artigo completo num lugar que você controla", "Só em papel", "Num arquivo no seu computador", "Em lugar nenhum"],
         "correta": 0,
         "porques": ["", "Papel não alcança ninguém.", "No computador ninguém lê.", "Sem publicar não há leitores."],
         "passos": ["Publique onde o seu público está.",
                    "Guarde o texto completo num lugar seu."],
         "x": "Um blog próprio (ou um repositório) guarda o histórico; as redes levam as pessoas até ele."},
    ],

    # ------------------------------------------------------------------ Comunidades
    "Comunidades e eventos": [
        {"k": "saida", "pergunta": "Depois do evento, mensagens curtas para as pessoas com quem você conversou, lembrando o assunto. O que aparece?",
         "codigo": c('''
            contatos = [("Ana", "falamos de RAG"), ("Bruno", "trabalha com MLOps"), ("Carla", "")]
            mensagens = [f"Oi, {nome}! Gostei da conversa: {assunto}." for nome, assunto in contatos if assunto]
            print(len(mensagens), mensagens[0])
         '''),
         "opcoes": ["2 Oi, Ana! Gostei da conversa: falamos de RAG.", "3 Oi, Ana! Gostei da conversa: falamos de RAG.", "2 Oi, Bruno! Gostei da conversa: trabalha com MLOps.", "1 Oi, Ana! Gostei da conversa: falamos de RAG."],
         "correta": 0,
         "porques": ["", "A Carla não tem assunto: fica de fora.", "A primeira é a da Ana.", "São 2 mensagens."],
         "passos": ["Só quem tem assunto anotado: Ana e Bruno.",
                    "2 mensagens.",
                    "A primeira é a da Ana."],
         "x": "Uma mensagem específica, mandada em um ou dois dias, transforma uma conversa de corredor em contato. A Carla ficou de fora porque o assunto não foi anotado: anote durante o evento."},
        {"k": "saida", "pergunta": "Com 2 horas por semana para comunidades, divididas entre 3, quanto tempo fica para cada uma?",
         "codigo": c('''
            horas_por_semana = 2
            comunidades = ["Python Brasil", "comunidade de dados local", "fórum de LLMs"]
            print(round(horas_por_semana * 60 / len(comunidades)), "min por comunidade")
         '''),
         "opcoes": ["40 min por comunidade", "120 min por comunidade", "2 min por comunidade", "6 min por comunidade"],
         "correta": 0,
         "porques": ["", "120 é o total, sem dividir.", "2 são as horas.", "A conta é em minutos: 120 / 3 = 40."],
         "passos": ["2 horas = 120 min.",
                    "120 / 3 = 40.",
                    "Sai <code>40 min por comunidade</code>."],
         "x": "Poucas comunidades acompanhadas de perto valem mais que muitas olhadas de longe. Duas ou três é um bom número."},
        {"k": "conceito", "pergunta": "Qual atitude mais gera oportunidades numa comunidade?",
         "opcoes": ["Ajudar: responder dúvidas e compartilhar o que aprendeu; pedir vem depois", "Só divulgar o seu currículo", "Ficar em silêncio para sempre", "Pedir emprego em todos os grupos"],
         "correta": 0,
         "porques": ["", "Só divulgar não cria relação.", "Silêncio ninguém vê.", "Pedir em todo lugar afasta."],
         "passos": ["Quem ajuda é lembrado.",
                    "Pedir vem depois de contribuir."],
         "x": "Quem ajuda é lembrado quando surge uma vaga ou um projeto."},
        {"k": "conceito", "pergunta": "Depois de um evento, o ideal é:",
         "opcoes": ["Mandar mensagens às pessoas com quem conversou e compartilhar o que aprendeu", "Esquecer até o próximo", "Adicionar todo mundo sem mensagem", "Reclamar do evento"],
         "correta": 0,
         "porques": ["", "Esquecer perde os contatos.", "Sem mensagem, o convite não diz nada.", "Reclamar não ajuda."],
         "passos": ["Mande mensagens às pessoas com quem conversou.",
                    "Compartilhe o que aprendeu."],
         "x": "Preparar, conversar, conectar e compartilhar: o evento rende mais depois que acaba."},
        {"k": "conceito", "pergunta": "Quantas comunidades acompanhar de perto?",
         "opcoes": ["Duas ou três", "Todas as que existirem", "Nenhuma", "Pelo menos vinte"],
         "correta": 0,
         "porques": ["", "Todas não dá para acompanhar.", "Nenhuma perde as oportunidades.", "Vinte é demais."],
         "passos": ["Com poucas, você participa de verdade.",
                    "Duas ou três é um bom número."],
         "x": "Com poucas, dá para participar de verdade e ser reconhecido."},
        {"k": "conceito", "pergunta": "Como se preparar para um meetup?",
         "opcoes": ["Ver a programação, escolher quem quer conhecer e ter uma apresentação curta de quem você é", "Chegar no fim", "Levar currículos impressos para todos", "Não se preparar"],
         "correta": 0,
         "porques": ["", "Chegar no fim perde as conversas.", "Currículo impresso para todos afasta.", "Sem preparo, as conversas não fluem."],
         "passos": ["Veja a programação e escolha com quem conversar.",
                    "Tenha uma frase pronta sobre você."],
         "x": "Uma frase pronta (\"estudo IA e estou fazendo um projeto de RAG para…\") facilita começar as conversas."},
        {"k": "conceito", "pergunta": "Você foi convidado para dar uma palestra curta (lightning talk) e acha que não sabe o suficiente. O que fazer?",
         "opcoes": ["Aceitar e falar de algo que você fez e aprendeu: experiência real interessa, mesmo de iniciante", "Recusar sempre", "Falar de algo que você nunca usou", "Copiar a palestra de alguém"],
         "correta": 0,
         "porques": ["", "Recusar sempre perde a chance.", "Falar do que não usou não convence.", "Copiar é desonesto."],
         "passos": ["Experiência real interessa, mesmo de iniciante.",
                    "Fale de algo que você fez."],
         "x": "Cinco minutos sobre um projeto seu ensinam muito, e fazem as pessoas virem conversar com você depois."},
        {"k": "conceito", "pergunta": "Numa comunidade online, como pedir ajuda?",
         "opcoes": ["Explicando o objetivo, o que tentou, o erro exato e um trecho mínimo de código", "\"Alguém ajuda?\"", "Mandando o projeto inteiro", "Marcando todos os administradores"],
         "correta": 0,
         "porques": ["", "\"Alguém ajuda?\" não diz o problema.", "O projeto inteiro ninguém lê.", "Marcar todos incomoda."],
         "passos": ["Diga o objetivo e o que tentou.",
                    "Mostre o erro exato e um trecho mínimo."],
         "x": "Pergunta bem feita recebe resposta rápida, e muitas vezes você mesmo acha a solução ao escrevê-la."},
        {"k": "conceito", "pergunta": "Para que servem os eventos e meetups?",
         "opcoes": ["Aprender com casos reais, conhecer pessoas da área e descobrir oportunidades", "Só para ganhar brindes", "Para substituir o estudo", "Para nada"],
         "correta": 0,
         "porques": ["", "Brindes não são o objetivo.", "Não substituem o estudo.", "Servem, sim."],
         "passos": ["Casos reais e pessoas da área.",
                    "E vagas que circulam antes de serem anunciadas."],
         "x": "Muitas vagas circulam entre pessoas antes de serem anunciadas."},
        {"k": "conceito", "pergunta": "Depois de ajudar várias pessoas num fórum, o que você ganhou?",
         "opcoes": ["Aprendizado (explicar fixa o conteúdo), reputação e contatos", "Nada", "Só trabalho extra", "Menos tempo para estudar e nada mais"],
         "correta": 0,
         "porques": ["", "Ganha, sim.", "Não é só trabalho.", "Explicar também é estudar."],
         "passos": ["Explicar fixa o conteúdo.",
                    "E traz reputação e contatos."],
         "x": "Responder dúvidas é estudar de outro jeito, e em público."},
    ],

    # ------------------------------------------------------------------ Certificações
    "Certificações (opcional)": [
        {"k": "saida", "pergunta": "Contando qual nuvem aparece nas vagas que você quer. Qual a mais pedida, e em que fração das vagas?",
         "codigo": c('''
            from collections import Counter
            vagas = ["AWS", "AWS", "Azure", "GCP", "AWS", "Azure"]
            nuvem, n = Counter(vagas).most_common(1)[0]
            print(nuvem, f"{n / len(vagas):.0%}")
         '''),
         "opcoes": ["AWS 50%", "Azure 33%", "GCP 17%", "AWS 3%"],
         "correta": 0,
         "porques": ["", "Azure aparece 2 vezes; AWS, 3.", "GCP aparece 1 vez.", "3 / 6 = 50%, e não 3%."],
         "passos": ["AWS aparece 3 vezes em 6.",
                    "3 / 6 = 0.5.",
                    "Sai <code>AWS 50%</code>."],
         "x": "Escolha a certificação pela nuvem e pelas vagas que você quer, não pela moda. Uma pesquisa rápida nas vagas responde."},
        {"k": "saida", "pergunta": "Um plano de estudos para a certificação, com 70% do tempo em prática. Quantas horas no total, e quantas construindo?",
         "codigo": c('''
            semanas, horas_por_semana = 8, 6
            pratica = 0.7
            print(semanas * horas_por_semana, round(semanas * horas_por_semana * pratica), "horas construindo")
         '''),
         "opcoes": ["48 34 horas construindo", "48 14 horas construindo", "14 48 horas construindo", "8 6 horas construindo"],
         "correta": 0,
         "porques": ["", "14 seria 30%.", "Está invertido.", "Isso são as semanas e as horas por semana."],
         "passos": ["Total: 8 × 6 = 48 horas.",
                    "70% de 48 = 33.6 → 34.",
                    "Sai <code>48 34 horas construindo</code>."],
         "x": "Estude construindo: subir uma API na nuvem ensina mais (e fica no portfólio) do que decorar simulados."},
        {"k": "conceito", "pergunta": "Certificações substituem projetos?",
         "opcoes": ["Não: são um complemento; o portfólio mostra o que você sabe fazer", "Sim, sempre", "Só as mais caras", "Sim, se forem muitas"],
         "correta": 0,
         "porques": ["", "Não substituem.", "O preço não muda isso.", "Quantidade não muda isso."],
         "passos": ["A certificação mostra que você estudou.",
                    "O projeto mostra que você faz."],
         "x": "A certificação diz que você estudou; o projeto mostra que você faz."},
        {"k": "conceito", "pergunta": "Como escolher uma certificação?",
         "opcoes": ["Pela nuvem e pelas ferramentas que aparecem nas vagas que você quer", "Pela mais famosa nas redes", "Pela mais barata, sempre", "Por sorteio"],
         "correta": 0,
         "porques": ["", "Fama não conversa com a vaga.", "Barata pode não servir para nada.", "Sorteio não é critério."],
         "passos": ["Olhe as vagas que você quer.",
                    "Escolha a nuvem e as ferramentas que elas pedem."],
         "x": "Uma certificação da nuvem que a empresa usa conversa direto com a vaga."},
        {"k": "conceito", "pergunta": "Qual a melhor forma de estudar para uma certificação técnica?",
         "opcoes": ["Praticar com projetos reais na plataforma e usar os simulados para achar as lacunas", "Decorar as respostas dos simulados", "Só assistir às aulas", "Fazer a prova sem estudar"],
         "correta": 0,
         "porques": ["", "Decorar não ensina.", "Só assistir não fixa.", "Sem estudar é perder dinheiro."],
         "passos": ["Pratique na plataforma.",
                    "Use os simulados para achar o que falta."],
         "x": "Os simulados mostram o que falta; a prática faz o conhecimento ficar."},
        {"k": "conceito", "pergunta": "Quando uma certificação vale mais a pena?",
         "opcoes": ["Quando as vagas da sua área pedem, ou para organizar o estudo de uma nuvem que você vai usar", "Sempre, para qualquer pessoa", "Nunca", "Só para quem já é sênior"],
         "correta": 0,
         "porques": ["", "Não vale para todos.", "Às vezes vale.", "Também vale para quem começa."],
         "passos": ["Quando as vagas pedem.",
                    "Ou para organizar o estudo de uma nuvem que você vai usar."],
         "x": "Ela organiza o estudo e passa no filtro de algumas vagas; não é um fim em si."},
        {"k": "conceito", "pergunta": "Você tem pouco tempo: um projeto completo na nuvem ou mais uma certificação?",
         "opcoes": ["O projeto, de preferência usando os serviços da certificação que você pretende fazer depois", "A certificação, sempre", "Nenhum dos dois", "Três certificações ao mesmo tempo"],
         "correta": 0,
         "porques": ["", "O projeto rende mais.", "Fazer nada não ajuda.", "Três ao mesmo tempo não cabe no pouco tempo."],
         "passos": ["O projeto serve de prática para a prova.",
                    "E entra no portfólio."],
         "x": "O projeto serve de prática para a prova e ainda entra no portfólio: o tempo rende duas vezes."},
        {"k": "conceito", "pergunta": "Como mostrar uma certificação no perfil?",
         "opcoes": ["Na seção de certificações, com o link de verificação, citando o projeto em que você aplicou o conteúdo", "Só no título do LinkedIn, em letras maiúsculas", "Escondida", "Repetida em todos os posts"],
         "correta": 0,
         "porques": ["", "Maiúsculas no título parecem exagero.", "Escondida não ajuda.", "Repetir cansa."],
         "passos": ["Na seção própria, com o link de verificação.",
                    "Cite o projeto em que você aplicou."],
         "x": "O link de verificação dá credibilidade; o projeto mostra o uso real."},
        {"k": "conceito", "pergunta": "Certificações de nuvem costumam ter validade. O que isso significa?",
         "opcoes": ["Precisam ser renovadas depois de alguns anos, porque os serviços mudam", "Valem para sempre", "Expiram em uma semana", "Só valem no país onde foram feitas"],
         "correta": 0,
         "porques": ["", "Elas expiram.", "Não é tão rápido.", "Valem em qualquer país."],
         "passos": ["Os serviços da nuvem mudam.",
                    "Por isso a certificação precisa ser renovada."],
         "x": "A nuvem muda rápido; a renovação garante que o conhecimento está atualizado."},
        {"k": "conceito", "pergunta": "Para quem vai trabalhar com ML numa nuvem específica, qual certificação faz mais sentido?",
         "opcoes": ["A de ML ou de IA da própria nuvem, depois de praticar os serviços dela", "Uma certificação de outra área, sem relação", "Nenhuma, nunca", "Todas as da nuvem ao mesmo tempo"],
         "correta": 0,
         "porques": ["", "Outra área não ajuda.", "Às vezes faz sentido.", "Todas de uma vez é demais."],
         "passos": ["A certificação de ML daquela nuvem conversa com o trabalho.",
                    "Pratique os serviços antes da prova."],
         "x": "Combine a certificação com o trabalho que você quer fazer, e pratique antes da prova."},
    ],
}
