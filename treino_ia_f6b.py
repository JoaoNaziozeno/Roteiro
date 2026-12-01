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
         "x": "Cada comando faz uma coisa simples, e o pipe passa a saída de um como entrada do próximo. Em segundos, você sabe qual serviço mais falha."},
        {"k": "saida", "pergunta": "O equivalente a <code>tail -n 3</code> e <code>head -n 2</code> num arquivo de 10 linhas. O que aparece?",
         "codigo": c('''
            linhas = [f"linha {i}" for i in range(1, 11)]
            print(linhas[-3:], linhas[:2])
         '''),
         "opcoes": ["['linha 8', 'linha 9', 'linha 10'] ['linha 1', 'linha 2']", "['linha 1', 'linha 2', 'linha 3'] ['linha 9', 'linha 10']", "['linha 10'] ['linha 1']", "['linha 7', 'linha 8', 'linha 9'] ['linha 1', 'linha 2']"],
         "correta": 0,
         "x": "<code>head</code> mostra o começo; <code>tail</code>, o fim. <code>tail -f</code> continua mostrando as linhas novas, ótimo para acompanhar um log de treino."},
        {"k": "saida", "pergunta": "Como o <code>du -sh * | sort -rh | head -n 2</code>: as duas pastas que mais ocupam disco. O que aparece?",
         "codigo": c('''
            pastas = {"dados": 12_400, "modelos": 3_200, "logs": 48_000, "src": 2}     # MB
            maiores = sorted(pastas, key=pastas.get, reverse=True)[:2]
            print(maiores, round(pastas["logs"] / 1024, 1), "GB em logs")
         '''),
         "opcoes": ["['logs', 'dados'] 46.9 GB em logs", "['dados', 'logs'] 46.9 GB em logs", "['logs', 'dados'] 48.0 GB em logs", "['src', 'modelos'] 46.9 GB em logs"],
         "correta": 0,
         "x": "Disco cheio é causa comum de treino que morre no meio. Logs e checkpoints antigos costumam ser os culpados."},
        {"k": "saida", "pergunta": "Como o <code>wc -l dados.csv</code>: quantas linhas o arquivo tem, e quantas são de dados (sem o cabeçalho)?",
         "codigo": c('''
            texto = "id,valor\\n1,10\\n2,20\\n3,30\\n"
            print(len(texto.splitlines()), len(texto.splitlines()) - 1)
         '''),
         "opcoes": ["4 3", "3 2", "4 4", "5 4"],
         "correta": 0,
         "x": "Contar as linhas antes de abrir um arquivo grande evita surpresas, e confere se a exportação veio inteira."},
        {"k": "lacuna", "pergunta": "Como o <code>grep -v INFO</code>: mostrar só as linhas que não têm INFO. Complete.",
         "codigo": c('''
            linhas = ["INFO ok", "ERROR falhou", "INFO ok"]
            print([l for l in linhas if "INFO" ____ l])
         '''),
         "opcoes": ["not in", "in", "==", "is"], "correta": 0, "saida": "['ERROR falhou']",
         "x": "<code>-v</code> inverte o filtro: útil para tirar o ruído e ver só o que importa."},
        {"k": "lacuna", "pergunta": "Como o <code>sort -n</code>: ordenar pelo valor numérico, e não como texto. Complete.",
         "codigo": c('''
            valores = ["10", "9", "100"]
            print(sorted(valores, key=____))
         '''),
         "opcoes": ["int", "str", "abs", "ord"], "correta": 0, "saida": "['9', '10', '100']",
         "x": "Como texto, \"100\" vem antes de \"9\" (a comparação é caractere por caractere). O <code>-n</code> do sort, como o key=int, compara números."},
        {"k": "erro", "pergunta": "O serviço é a 4ª coluna (no <code>cut -f4</code>, contada a partir de 1). Em qual linha está o erro?",
         "codigo": c('''
            linha = "2026-03-01 10:00 ERROR api timeout"
            servico = linha.split()[4]
            print(servico)
         '''),
         "linha": 2, "correcao": "servico = linha.split()[3]", "saida": "api",
         "x": "O cut conta as colunas a partir de 1; o Python, a partir de 0. Essa diferença de um é um clássico."},
        {"k": "erro", "pergunta": "Como o <code>uniq -c</code>, que só junta linhas iguais vizinhas, a contagem precisa de dados ordenados. Em qual linha está o erro?",
         "codigo": c('''
            from itertools import groupby
            servicos = ["api", "banco", "api"]
            contagem = [(s, len(list(g))) for s, g in groupby(servicos)]
            print(contagem)
         '''),
         "linha": 3, "correcao": "contagem = [(s, len(list(g))) for s, g in groupby(sorted(servicos))]", "saida": "[('api', 2), ('banco', 1)]",
         "x": "Por isso o sort vem antes do uniq no pipe: sem ordenar, repetições separadas são contadas como coisas diferentes."},
        {"k": "conceito", "pergunta": "O que estes dois comandos fazem?",
         "codigo": c('''
            nohup python treinar.py > treino.log 2>&1 &
            tail -f treino.log
         '''),
         "opcoes": ["Rodam o treino em segundo plano (ele continua depois de sair do SSH) e acompanham o log ao vivo", "Apagam o log", "Instalam o Python", "Param o treino"],
         "correta": 0,
         "x": "O tmux é a alternativa: uma sessão que continua viva e à qual você volta depois."},
        {"k": "conceito", "pergunta": "O que o pipe <code>|</code> faz?",
         "opcoes": ["Manda a saída de um comando como entrada do próximo", "Salva a saída num arquivo", "Roda dois comandos ao mesmo tempo, sem ligação", "Apaga a saída"],
         "correta": 0,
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
         "x": "Gatilhos (on), jobs e passos (steps). Este roda os testes a cada push na main e a cada pull request: é a integração contínua."},
        {"k": "saida", "pergunta": "A condição do job de deploy, como em <code>if: github.event_name == 'push' &amp;&amp; github.ref == 'refs/heads/main'</code>. O que aparece?",
         "codigo": c('''
            def deve_publicar(evento, ref):
                return evento == "push" and ref == "refs/heads/main"

            print(deve_publicar("push", "refs/heads/main"), deve_publicar("pull_request", "refs/heads/main"), deve_publicar("push", "refs/heads/teste"))
         '''),
         "opcoes": ["True False False", "True True False", "True True True", "False False False"],
         "correta": 0,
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
         "x": "Se os testes falham, o build e o deploy nem começam. É a cadeia que protege a produção."},
        {"k": "saida", "pergunta": "Quais ações não estão com a versão fixa?",
         "codigo": c('''
            acoes = ["actions/checkout@v4", "actions/setup-python@v5", "algum/acao@main"]
            print([a for a in acoes if a.endswith("@main")])
         '''),
         "opcoes": ["['algum/acao@main']", "[]", "['actions/checkout@v4']", "['actions/checkout@v4', 'actions/setup-python@v5', 'algum/acao@main']"],
         "correta": 0,
         "x": "Uma ação em @main pode mudar a qualquer momento, até para algo malicioso. Fixe a versão (nas ações de terceiros, de preferência pelo hash do commit)."},
        {"k": "lacuna", "pergunta": "A chave da nuvem fica nos secrets do repositório, e o workflow a lê pelo contexto secrets. Complete a checagem de que o segredo existe.",
         "codigo": c('''
            secrets = {"AWS_ACCESS_KEY_ID": "***", "AWS_SECRET_ACCESS_KEY": "***"}
            print("AWS_SECRET_ACCESS_KEY" ____ secrets)
         '''),
         "opcoes": ["in", "not in", "==", "is"], "correta": 0, "saida": "True",
         "x": "Os secrets não aparecem no código nem nos logs (o Actions os mascara). Nunca escreva a chave no YAML."},
        {"k": "lacuna", "pergunta": "Uma matriz de testes roda o mesmo job em cada combinação de versão do Python e sistema. Quantas execuções? Complete.",
         "codigo": c('''
            matriz = {"python": ["3.10", "3.11", "3.12"], "os": ["ubuntu-latest", "windows-latest"]}
            print(len(matriz["python"]) ____ len(matriz["os"]), "execuções")
         '''),
         "opcoes": ["*", "+", "-", "//"], "correta": 0, "saida": "6 execuções",
         "x": "A matriz pega erros que só aparecem numa versão ou num sistema, sem você escrever um job para cada combinação."},
        {"k": "erro", "pergunta": "Um push num ramo de experimento não deveria publicar nada. Em qual linha está o erro?",
         "codigo": c('''
            def deve_publicar(evento, ref):
                return evento == "push"

            print(deve_publicar("push", "refs/heads/experimento"))
         '''),
         "linha": 2, "correcao": '    return evento == "push" and ref == "refs/heads/main"', "saida": "False",
         "x": "Sem checar o ramo, qualquer push vai para produção. Restrinja o deploy à main (e, de preferência, a um ambiente protegido)."},
        {"k": "erro", "pergunta": "Com os testes falhando, o deploy não deveria rodar. Em qual linha está o erro?",
         "codigo": c('''
            needs = {"deploy": []}
            resultado = {"testes": "falhou"}
            roda_deploy = all(resultado[j] == "passou" for j in needs["deploy"])
            print(roda_deploy)
         '''),
         "linha": 1, "correcao": 'needs = {"deploy": ["testes"]}', "saida": "False",
         "x": "Sem o <code>needs: testes</code>, os jobs rodam em paralelo, e o deploy não espera ninguém. A dependência é o que faz os testes protegerem a produção."},
        {"k": "conceito", "pergunta": "O que é CI (integração contínua)?",
         "opcoes": ["Rodar testes e checagens automaticamente a cada mudança enviada", "Publicar manualmente toda sexta-feira", "Escrever a documentação", "Comprar servidores"],
         "correta": 0,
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
         "x": "O estado desejado continua 3; o atual caiu para 2. A diferença vira uma ação: subir 1 pod."},
        {"k": "saida", "pergunta": "Um service distribui os pedidos entre os pods (aqui, em rodízio). Para 5 pedidos, o que aparece?",
         "codigo": c('''
            pods = ["pod-a", "pod-b", "pod-c"]
            pedidos = range(5)
            print([pods[i % len(pods)] for i in pedidos])
         '''),
         "opcoes": ["['pod-a', 'pod-b', 'pod-c', 'pod-a', 'pod-b']", "['pod-a', 'pod-a', 'pod-a', 'pod-a', 'pod-a']", "['pod-a', 'pod-b', 'pod-c']", "['pod-c', 'pod-b', 'pod-a', 'pod-c', 'pod-b']"],
         "correta": 0,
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
         "x": "Réplicas × uso ÷ alvo. Com mais réplicas dividindo a carga, o uso de cada uma volta para perto dos 60%."},
        {"k": "lacuna", "pergunta": "No deployment, o número de cópias desejadas fica num campo próprio. Complete.",
         "codigo": c('''
            deployment = {"kind": "Deployment", "spec": {"replicas": 3, "template": {"containers": [{"image": "minha-api:1.0"}]}}}
            print(deployment["spec"]["____"])
         '''),
         "opcoes": ["replicas", "template", "kind", "image"], "correta": 0, "saida": "3",
         "x": "Mudar de 3 para 5 é só editar esse número e aplicar: o Kubernetes faz o resto."},
        {"k": "lacuna", "pergunta": "Atualização gradual (rolling update): os pods da versão nova substituem os antigos, um por vez. Complete.",
         "codigo": c('''
            pods = ["v1", "v1", "v1"]
            for i in range(len(pods)):
                pods[i] = "____"
                print(pods)
         '''),
         "opcoes": ["v2", "v1", "v3", "v0"], "correta": 0, "saida": "['v2', 'v1', 'v1']\n['v2', 'v2', 'v1']\n['v2', 'v2', 'v2']",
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
         "x": "A diferença é desejado − atual. Com o sinal trocado, o sistema achava que estava sobrando pod."},
        {"k": "erro", "pergunta": "Com a CPU acima do alvo, o número de réplicas deveria subir. Em qual linha está o erro?",
         "codigo": c('''
            import math
            uso_atual, alvo, replicas = 90, 60, 4
            novas = math.ceil(replicas * alvo / uso_atual)
            print(novas)
         '''),
         "linha": 3, "correcao": "novas = math.ceil(replicas * uso_atual / alvo)", "saida": "6",
         "x": "Com a razão invertida, o sistema reduziria as réplicas justamente quando a carga está alta."},
        {"k": "conceito", "pergunta": "O que é um pod?",
         "opcoes": ["A menor unidade do Kubernetes: um ou mais contêineres rodando juntos", "Um servidor físico", "Um arquivo YAML", "Um banco de dados"],
         "correta": 0,
         "x": "O deployment cuida das réplicas de pods; o service dá um endereço estável para elas."},
        {"k": "conceito", "pergunta": "Quando NÃO vale a pena usar Kubernetes?",
         "opcoes": ["Num projeto pequeno ou com pouca gente: um contêiner gerenciado resolve com muito menos trabalho", "Quando há muitos serviços e equipes", "Quando a escala é enorme", "Sempre vale"],
         "correta": 0,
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
         "x": "Tarefa idempotente: rodar duas vezes dá o mesmo resultado que rodar uma. Com novas tentativas, mensagens repetidas são normais, e o sistema precisa aguentar."},
        {"k": "lacuna", "pergunta": "Numa fila, a primeira tarefa que chegou é a primeira a ser atendida. Complete.",
         "codigo": c('''
            fila = ["primeira", "segunda", "terceira"]
            print(fila.pop(____))
         '''),
         "opcoes": ["0", "-1", "1", "2"], "correta": 0, "saida": "primeira",
         "x": "Para filas em Python, prefira <code>collections.deque</code> (o popleft é rápido); em produção, um serviço como RabbitMQ, SQS ou Redis."},
        {"k": "lacuna", "pergunta": "Ao aceitar uma tarefa que ainda vai ser processada, a API devolve o código que significa \"recebido, em andamento\". Complete.",
         "codigo": c('''
            codigos = {200: "OK", 201: "Created", 202: "Accepted", 204: "No Content"}
            print(codigos[____])
         '''),
         "opcoes": ["202", "200", "201", "204"], "correta": 0, "saida": "Accepted",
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
         "x": "Sem limite, uma tarefa problemática ocupa o trabalhador por muito tempo (ou para sempre). O limite separa o temporário do que precisa de investigação."},
        {"k": "conceito", "pergunta": "O que a API devolve ao receber uma tarefa longa?",
         "opcoes": ["Um id (e o status inicial), para o cliente acompanhar depois", "O resultado pronto, depois de 10 minutos", "Nada", "Um erro 500"],
         "correta": 0,
         "x": "O cliente consulta o status pelo id (ou recebe um aviso, por webhook, quando terminar)."},
        {"k": "conceito", "pergunta": "Por que separar a API e os trabalhadores com uma fila?",
         "opcoes": ["A API responde rápido, e os picos ficam na fila, processados no ritmo que os trabalhadores aguentam", "Para gastar mais servidores", "Porque a API não pode chamar funções", "Para esconder erros"],
         "correta": 0,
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
         "x": "Sem o filtro, o mais próximo seria o documento da outra empresa. Com o pgvector, o RAG usa SQL normal: filtros, permissões e busca vetorial no mesmo banco."},
        {"k": "lacuna", "pergunta": "O valor guardado vale até o segundo 60. Aos 75 segundos, ele ainda vale? Complete a checagem.",
         "codigo": c('''
            expira_em, agora = 60, 75
            valido = agora ____ expira_em
            print(valido)
         '''),
         "opcoes": ["<", ">", ">=", "!="], "correta": 0, "saida": "False",
         "x": "Depois de expirar, a leitura vai ao banco e o cache é preenchido de novo, com o valor atualizado."},
        {"k": "lacuna", "pergunta": "Escolhendo onde guardar cada dado: o permanente no Postgres; o rápido e temporário no Redis. Complete.",
         "codigo": c('''
            onde = {"pedidos": "Postgres", "sessão do usuário (30 min)": "Redis", "contador de limite por minuto": "____"}
            print(onde["contador de limite por minuto"] == onde["sessão do usuário (30 min)"])
         '''),
         "opcoes": ["Redis", "Postgres", "CSV", "Git"], "correta": 0, "saida": "True",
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
         "x": "Filtrar depois do LIMIT pode deixar a resposta vazia (ou errada). No SQL com pgvector, o WHERE vem junto da busca, na mesma consulta."},
        {"k": "conceito", "pergunta": "O que o pgvector acrescenta ao Postgres?",
         "opcoes": ["Um tipo de coluna para vetores e operadores de distância, com índices para busca vetorial", "Um cache em memória", "Uma fila de mensagens", "Um servidor web"],
         "correta": 0,
         "x": "Com ele, embeddings, metadados e permissões ficam no mesmo banco, e a busca é uma consulta SQL."},
        {"k": "conceito", "pergunta": "O Redis caiu e reiniciou vazio. O que deveria acontecer com o sistema?",
         "opcoes": ["Continuar funcionando, mais lento, buscando no Postgres e reconstruindo o cache", "Perder os pedidos dos clientes", "Parar até alguém restaurar o Redis", "Apagar o Postgres"],
         "correta": 0,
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
         "x": "O Gradio liga os componentes aos argumentos pela posição: a caixa de texto vira texto; o slider, limite."},
        {"k": "saida", "pergunta": "Escolhendo a ferramenta pelo tipo de interface. O que aparece?",
         "codigo": c('''
            uso = {"demo de um modelo com entrada e saída": "Gradio", "painel com filtros e gráficos": "Streamlit", "chat com histórico": "Gradio"}
            print(list(uso.values()).count("Gradio"), uso["painel com filtros e gráficos"])
         '''),
         "opcoes": ["2 Streamlit", "3 Gradio", "1 Streamlit", "2 Gradio"],
         "correta": 0,
         "x": "Gradio: uma função vira interface em poucas linhas, ótimo para demos de modelos. Streamlit: um script vira um app de dados, ótimo para dashboards."},
        {"k": "lacuna", "pergunta": "A função do chat precisa entregar a resposta ao Gradio. Complete.",
         "codigo": c('''
            def responder(mensagem, historico):
                ____ f"Eco: {mensagem}"

            print(responder("oi", []))
         '''),
         "opcoes": ["return", "print", "yield", "pass"], "correta": 0, "saida": "Eco: oi",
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
         "x": "Com uma chave diferente a cada clique, o cache nunca acerta e o modelo é recarregado sempre. A chave do cache precisa ser estável."},
        {"k": "conceito", "pergunta": "Onde publicar de graça uma demo Gradio?",
         "opcoes": ["No Hugging Face Spaces", "No README do GitHub, como texto", "Num pen drive", "Só no seu computador"],
         "correta": 0,
         "x": "Um link para testar a demo vale mais que qualquer print no portfólio."},
        {"k": "conceito", "pergunta": "Onde guardar a chave de API numa demo publicada no Spaces?",
         "opcoes": ["Nos secrets do Space, lida como variável de ambiente", "No código do app.py", "No README", "Num comentário do código"],
         "correta": 0,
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
         "x": "Pela rede só passa texto: o objeto vira JSON na ida e volta a ser objeto na chegada."},
        {"k": "saida", "pergunta": "CORS: o servidor diz de quais origens aceita chamadas feitas por páginas. Para duas páginas chamando a API, o que aparece?",
         "codigo": c('''
            permitidas = {"https://meusite.exemplo"}
            for origem in ["https://meusite.exemplo", "https://outro.exemplo"]:
                print(origem, "liberado" if origem in permitidas else "bloqueado pelo navegador")
         '''),
         "opcoes": ["https://meusite.exemplo liberado\nhttps://outro.exemplo bloqueado pelo navegador", "https://meusite.exemplo liberado\nhttps://outro.exemplo liberado", "https://meusite.exemplo bloqueado pelo navegador\nhttps://outro.exemplo liberado", "https://meusite.exemplo bloqueado pelo navegador\nhttps://outro.exemplo bloqueado pelo navegador"],
         "correta": 0,
         "x": "O CORS se resolve no servidor (no FastAPI, com o CORSMiddleware e a lista de origens), e não no JavaScript da página."},
        {"k": "saida", "pergunta": "No fetch, <code>res.ok</code> é verdadeiro para os códigos de 200 a 299. Para quatro respostas, o que aparece?",
         "codigo": c('''
            def ok(status):
                return 200 <= status < 300

            print([ok(s) for s in [200, 201, 404, 500]])
         '''),
         "opcoes": ["[True, True, False, False]", "[True, False, False, False]", "[True, True, True, False]", "[True, True, True, True]"],
         "correta": 0,
         "x": "O fetch não dá erro com 404 ou 500: só falha se a rede cair. Confira <code>res.ok</code> e mostre uma mensagem de erro na página."},
        {"k": "lacuna", "pergunta": "Na ida, o objeto vira texto JSON (no JavaScript, JSON.stringify). Complete o equivalente em Python.",
         "codigo": c('''
            import json
            print(json.____({"area": 70}))
         '''),
         "opcoes": ["dumps", "loads", "dump", "load"], "correta": 0, "saida": '{"area": 70}',
         "x": "No fetch: <code>body: JSON.stringify(dados)</code>, com o cabeçalho <code>Content-Type: application/json</code>."},
        {"k": "lacuna", "pergunta": "Só as respostas de 200 a 299 são sucesso. Complete a checagem.",
         "codigo": c('''
            status = 404
            mensagem = "ok" if 200 <= status ____ 300 else "erro: tente de novo"
            print(mensagem)
         '''),
         "opcoes": ["<", ">", ">=", "!="], "correta": 0, "saida": "erro: tente de novo",
         "x": "Mostre o erro na página, em vez de deixar a pessoa esperando: o fetch não avisa sozinho quando o servidor responde 404 ou 500."},
        {"k": "erro", "pergunta": "A chave da API do LLM nunca deveria aparecer no JavaScript da página. Em qual linha está o erro?",
         "codigo": c('''
            pagina_js = 'fetch("/api/perguntar", {method: "POST", headers: {"Authorization": "Bearer sk-123"}})'
            print("sk-" not in pagina_js)
         '''),
         "linha": 1, "correcao": "pagina_js = 'fetch(\"/api/perguntar\", {method: \"POST\"})'", "saida": "True",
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
         "x": "Confira o status antes de ler os dados. Uma mensagem clara (e um botão de tentar de novo) vale mais que uma tela em branco."},
        {"k": "conceito", "pergunta": "Qual a função do JavaScript na página?",
         "opcoes": ["Dar comportamento: reagir a cliques, chamar a API e atualizar a página", "Definir a estrutura do conteúdo", "Definir as cores e a fonte", "Guardar os dados no servidor"],
         "correta": 0,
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
         "x": "401: não sei quem você é. 403: sei quem você é, mas você não pode. Autenticação é quem; autorização é o quê; limite de uso é quanto."},
        {"k": "saida", "pergunta": "Tokens têm validade. Conferindo o mesmo token em três momentos, o que aparece?",
         "codigo": c('''
            token = {"usuario": "ana", "expira_em": 1_000}
            for agora in [900, 1_000, 1_100]:
                print(agora, "válido" if agora < token["expira_em"] else "expirado")
         '''),
         "opcoes": ["900 válido\n1000 expirado\n1100 expirado", "900 válido\n1000 válido\n1100 expirado", "900 válido\n1000 válido\n1100 válido", "900 expirado\n1000 expirado\n1100 expirado"],
         "correta": 0,
         "x": "Validade curta limita o estrago de um token vazado. Tokens assinados (como o JWT) não podem ser alterados sem que a assinatura denuncie."},
        {"k": "lacuna", "pergunta": "Para comparar hashes e tokens, use a comparação que leva sempre o mesmo tempo. Complete.",
         "codigo": c('''
            import hmac
            print(hmac.____("abc", "abc"), hmac.compare_digest("abc", "abd"))
         '''),
         "opcoes": ["compare_digest", "new", "digest", "HMAC"], "correta": 0, "saida": "True False",
         "x": "Uma comparação comum para no primeiro caractere diferente, e o tempo de resposta pode vazar informação. <code>compare_digest</code> evita isso."},
        {"k": "lacuna", "pergunta": "Qual código HTTP indica que o limite de uso foi excedido? Complete.",
         "codigo": c('''
            codigos = {401: "não autenticado", 403: "sem permissão", 429: "limite de uso excedido"}
            print(codigos[____])
         '''),
         "opcoes": ["429", "401", "403", "500"], "correta": 0, "saida": "limite de uso excedido",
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
         "x": "401 pede para a pessoa se identificar; 403 diz que, mesmo identificada, ela não pode. Códigos certos ajudam o front-end a mostrar a mensagem certa."},
        {"k": "conceito", "pergunta": "Autorização responde:",
         "opcoes": ["O que esta pessoa pode fazer", "Quem é esta pessoa", "Quantos pedidos ela fez", "Qual é a senha dela"],
         "correta": 0,
         "x": "Quem é: autenticação. O que pode: autorização. Quanto pode: limite de uso."},
        {"k": "conceito", "pergunta": "Num produto com LLM, por que limitar também os tokens por usuário, e não só o número de pedidos?",
         "opcoes": ["Um pedido pode custar 100 vezes mais que outro; a cota de tokens protege o orçamento contra abusos", "Porque os pedidos não podem ser contados", "Para deixar o modelo mais rápido", "Não faz sentido"],
         "correta": 0,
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
         "x": "Com os spans, a lentidão deixa de ser um mistério: aqui, 84% do tempo é o LLM. Otimizar a busca não adiantaria."},
        {"k": "saida", "pergunta": "Latências de 100 pedidos: 90 rápidos e 10 lentos. Média, mediana (p50) e p95, em ms. O que aparece?",
         "codigo": c('''
            import numpy as np
            latencias = [800] * 90 + [6000] * 10      # ms
            print(int(np.mean(latencias)), int(np.percentile(latencias, 50)), int(np.percentile(latencias, 95)))
         '''),
         "opcoes": ["1320 800 6000", "800 800 800", "1320 1320 1320", "6000 800 1320"],
         "correta": 0,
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
         "x": "Falhas reais são os melhores testes: entram no eval com a resposta certa, e cada mudança futura precisa passar por elas."},
        {"k": "lacuna", "pergunta": "Complete para calcular o p95 da latência.",
         "codigo": c('''
            import numpy as np
            latencias = [100] * 94 + [5000] * 6
            print(int(np.percentile(latencias, ____)))
         '''),
         "opcoes": ["95", "50", "0", "90"], "correta": 0, "saida": "5000",
         "x": "O p95 é o valor abaixo do qual ficam 95% dos pedidos. Alertas no p95 pegam lentidões que a média esconde."},
        {"k": "lacuna", "pergunta": "A duração de um span é o fim menos o início. Complete (em milissegundos).",
         "codigo": c('''
            inicio, fim = 10.250, 12.100       # segundos
            print(round((fim ____ inicio) * 1000), "ms")
         '''),
         "opcoes": ["-", "+", "*", "/"], "correta": 0, "saida": "1850 ms",
         "x": "Ferramentas de observabilidade (como o OpenTelemetry e as feitas para LLMs) medem isso sozinhas, em cada etapa."},
        {"k": "erro", "pergunta": "O alerta deveria disparar quando os 5% mais lentos passam de 3 segundos. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            latencias = [800] * 90 + [6000] * 10
            alerta = np.mean(latencias) > 3000
            print(bool(alerta))
         '''),
         "linha": 3, "correcao": "alerta = np.percentile(latencias, 95) > 3000", "saida": "True",
         "x": "A média ficou em 1,3 s e o alerta não disparou, mas 10% das pessoas esperam 6 s. Alerte pelo p95 (ou pelo p99)."},
        {"k": "erro", "pergunta": "O rastro guarda o prompt, mas não deveria guardar dados pessoais. Em qual linha está o erro?",
         "codigo": c('''
            import re
            prompt = "Cliente Ana, CPF 123.456.789-00, pergunta sobre o boleto."
            span = {"etapa": "chamar LLM", "prompt": prompt}
            print("123.456.789-00" in span["prompt"])
         '''),
         "linha": 3, "correcao": 'span = {"etapa": "chamar LLM", "prompt": re.sub(r"\\d{3}\\.\\d{3}\\.\\d{3}-\\d{2}", "[CPF]", prompt)}', "saida": "False",
         "x": "Rastros são ótimos para depurar e péssimos para guardar CPF. Mascare antes de registrar, e defina por quanto tempo os rastros ficam guardados."},
        {"k": "conceito", "pergunta": "O que é um span?",
         "opcoes": ["Uma etapa medida dentro de um rastro (busca, rerank, chamada ao LLM), com início, fim e detalhes", "Um tipo de token", "Um erro de rede", "Um modelo pequeno"],
         "correta": 0,
         "x": "O rastro junta os spans de um pedido: dá para ver o caminho inteiro e onde o tempo (e o dinheiro) foi gasto."},
        {"k": "conceito", "pergunta": "Quais métricas acompanhar num sistema com LLM?",
         "opcoes": ["Custo, latência (p95), taxa de erros e o feedback dos usuários", "Só o número de usuários", "Só o uso de CPU", "Só o tamanho do prompt"],
         "correta": 0,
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
         "x": "Uma boa linha tem ação + resultado medido + como: \"Reduzi o erro em 23% com XGBoost\". \"Responsável por\" descreve um cargo, não um resultado."},
        {"k": "saida", "pergunta": "Uma história no método STAR. O que aparece?",
         "codigo": c('''
            historia = {"Situação": "previsões manuais erravam 30%", "Tarefa": "automatizar a previsão", "Ação": "criei um modelo com dados de vendas e clima", "Resultado": "erro caiu para 18%"}
            print("".join(k[0] for k in historia), historia["Resultado"])
         '''),
         "opcoes": ["STAR erro caiu para 18%", "STAR previsões manuais erravam 30%", "SATR erro caiu para 18%", "STAR criei um modelo com dados de vendas e clima"],
         "correta": 0,
         "x": "Situação, Tarefa, Ação e Resultado: uma estrutura que mantém a resposta curta e termina no que importa, o resultado."},
        {"k": "lacuna", "pergunta": "No currículo, as experiências vêm da mais recente para a mais antiga. Complete.",
         "codigo": c('''
            experiencias = [("2021", "estágio"), ("2024", "cientista de dados"), ("2023", "analista")]
            print([cargo for _, cargo in sorted(experiencias, reverse=____)])
         '''),
         "opcoes": ["True", "False", "None", "0"], "correta": 0, "saida": "['cientista de dados', 'analista', 'estágio']",
         "x": "Quem lê começa pelo que você faz hoje. A ordem cronológica inversa é o padrão esperado."},
        {"k": "conceito", "pergunta": "Uma boa linha de currículo tem:",
         "opcoes": ["Uma ação, um resultado com número e como você chegou lá", "Só a lista de tecnologias", "Adjetivos como \"proativo\"", "A descrição do cargo copiada da vaga"],
         "correta": 0,
         "x": "Resultado com número é o que diferencia quem fez de quem só estava lá."},
        {"k": "conceito", "pergunta": "Quantas páginas deve ter o currículo de quem está começando?",
         "opcoes": ["Uma", "Três", "Cinco", "Quanto mais, melhor"],
         "correta": 0,
         "x": "Uma página obriga a escolher o que importa, e o recrutador lê em menos de um minuto."},
        {"k": "conceito", "pergunta": "Num estudo de caso de ML na entrevista, comece por:",
         "opcoes": ["Entender o problema de negócio e como medir o sucesso, antes de falar de modelos", "Dizer qual modelo usaria", "Escrever código", "Falar das suas certificações"],
         "correta": 0,
         "x": "Perguntas de esclarecimento mostram método: quem usa a previsão, que erro custa mais caro, que dados existem."},
        {"k": "conceito", "pergunta": "Você não sabe a resposta de uma pergunta técnica. O que fazer?",
         "opcoes": ["Dizer o que sabe, raciocinar em voz alta sobre como descobriria e ser honesto sobre o limite", "Inventar uma resposta confiante", "Ficar em silêncio", "Mudar de assunto"],
         "correta": 0,
         "x": "Entrevistadores avaliam o raciocínio, não só a resposta. Inventar é o que mais pesa contra."},
        {"k": "conceito", "pergunta": "Para quais etapas técnicas se preparar em vagas de IA?",
         "opcoes": ["Programação (Python), SQL, fundamentos de ML e desenho de sistemas", "Só perguntas de personalidade", "Só matemática avançada", "Só o seu projeto favorito"],
         "correta": 0,
         "x": "E conte os seus projetos com o método STAR: é quase certo que vão perguntar."},
        {"k": "conceito", "pergunta": "Como adaptar o currículo para uma vaga?",
         "opcoes": ["Destacar os projetos e as palavras-chave que combinam com a vaga, sem inventar nada", "Copiar a descrição da vaga inteira", "Mandar o mesmo currículo para todas", "Acrescentar tecnologias que você nunca usou"],
         "correta": 0,
         "x": "Adaptar é escolher o que mostrar primeiro; inventar aparece na primeira pergunta técnica."},
        {"k": "conceito", "pergunta": "No fim da entrevista, perguntam se você tem perguntas. O que fazer?",
         "opcoes": ["Fazer 1 ou 2 perguntas sobre o time, os desafios e como medem o sucesso", "Dizer que não tem nenhuma", "Perguntar só do salário", "Perguntar se passou"],
         "correta": 0,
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
         "x": "Documentação e issues pequenas são o melhor começo: você aprende o fluxo do projeto sem precisar entender tudo. Antes de começar, comente na issue avisando."},
        {"k": "saida", "pergunta": "O fluxo de contribuição, na ordem. O branch vem antes dos commits? E qual é o último passo?",
         "codigo": c('''
            passos = ["fork", "clone", "criar branch", "commit", "push", "abrir PR"]
            print(passos.index("criar branch") < passos.index("commit"), passos[-1])
         '''),
         "opcoes": ["True abrir PR", "False abrir PR", "True push", "False fork"],
         "correta": 0,
         "x": "Trabalhe num branch próprio, nunca direto na main do fork: assim dá para abrir vários PRs e atualizar cada um sem bagunça."},
        {"k": "saida", "pergunta": "No GitHub, palavras como \"Fixes #1234\" na descrição do PR fecham a issue quando ele é aceito. Esta descrição fecha?",
         "codigo": c('''
            descricao = "Corrige o exemplo do tutorial. Fixes #1234"
            fecha = any(p in descricao for p in ["Fixes #", "Closes #", "Resolves #"])
            print(fecha)
         '''),
         "opcoes": ["True", "False", "None", "Fixes"],
         "correta": 0,
         "x": "Isso liga o PR à issue: quem revisa entende o contexto, e a issue fecha sozinha quando o PR entra."},
        {"k": "conceito", "pergunta": "Antes de começar a trabalhar numa issue, você deve:",
         "opcoes": ["Ler o guia de contribuição (CONTRIBUTING) e comentar na issue que vai trabalhar nela", "Abrir o PR direto, sem avisar", "Reescrever o projeto inteiro", "Mandar mensagem privada ao mantenedor pedindo prioridade"],
         "correta": 0,
         "x": "Assim você não duplica o trabalho de outra pessoa, e o mantenedor pode dizer se a ideia faz sentido."},
        {"k": "conceito", "pergunta": "Uma boa descrição de PR explica:",
         "opcoes": ["O que muda, por que (a issue) e como você testou", "Só \"update\"", "A sua biografia", "Nada: o código fala por si"],
         "correta": 0,
         "x": "Quanto mais fácil de revisar, mais rápido o PR entra."},
        {"k": "conceito", "pergunta": "Como receber uma revisão com críticas?",
         "opcoes": ["Agradecer, perguntar o que não entendeu e ajustar; a revisão é sobre o código, não sobre você", "Discutir até o revisor desistir", "Fechar o PR", "Ignorar"],
         "correta": 0,
         "x": "A revisão é aula de graça com quem conhece o projeto."},
        {"k": "conceito", "pergunta": "O mantenedor não responde o seu PR há 5 dias. O que fazer?",
         "opcoes": ["Esperar com paciência; depois de um tempo razoável, deixar um lembrete educado no PR", "Marcar todo mundo do projeto todo dia", "Reclamar nas redes sociais", "Apagar o fork"],
         "correta": 0,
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
         "x": "Um PR que quebra os testes volta na hora. Rodar o mesmo que a CI roda poupa uma rodada de revisão."},
        {"k": "conceito", "pergunta": "Por que começar por documentação?",
         "opcoes": ["É uma contribuição útil e de baixo risco, que ensina como o projeto funciona e como os mantenedores revisam", "Porque código é proibido para iniciantes", "Porque documentação não é revisada", "Não vale a pena"],
         "correta": 0,
         "x": "Quem está chegando enxerga as partes confusas da documentação melhor que quem já sabe tudo."},
        {"k": "conceito", "pergunta": "O que a contribuição open source acrescenta ao seu perfil?",
         "opcoes": ["Mostra que você trabalha no código de outras pessoas, recebe revisão e se comunica bem", "Substitui a experiência profissional sempre", "Garante emprego", "Nada"],
         "correta": 0,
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
         "x": "Artigos técnicos de 5 a 8 minutos costumam ser lidos até o fim. Se passar muito disso, talvez sejam dois artigos."},
        {"k": "saida", "pergunta": "Conferindo se os títulos trazem um resultado concreto (aqui, um número). O que aparece?",
         "codigo": c('''
            titulos = ["Minha jornada em IA", "Como reduzi em 40% o custo de um RAG com cache de prompt"]
            print([any(ch.isdigit() for ch in t) for t in titulos])
         '''),
         "opcoes": ["[False, True]", "[True, True]", "[False, False]", "[True, False]"],
         "correta": 0,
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
         "x": "Escreva uma vez, com cuidado, e adapte: o post leva ao artigo; a thread conta os passos. Cada formato alcança gente diferente."},
        {"k": "conceito", "pergunta": "Um bom título técnico:",
         "opcoes": ["Diz o problema e o resultado, de forma específica", "É vago, para criar mistério", "Usa só palavras da moda", "É o mais curto possível, sem informação"],
         "correta": 0,
         "x": "O título é o que decide se alguém vai ler. Específico ganha de genérico."},
        {"k": "conceito", "pergunta": "Por que escrever sobre o que você acabou de aprender?",
         "opcoes": ["Você ainda lembra das dúvidas de quem está começando, e escrever fixa o aprendizado", "Porque ninguém mais escreveu sobre isso", "Para parecer especialista", "Não vale a pena"],
         "correta": 0,
         "x": "Quem acabou de aprender explica sem pular os passos que um especialista acha óbvios."},
        {"k": "conceito", "pergunta": "Antes de publicar código num artigo:",
         "opcoes": ["Rodar de novo, do zero, e conferir que não há chaves nem dados privados", "Copiar do notebook sem testar", "Tirar todos os comentários", "Publicar só o print"],
         "correta": 0,
         "x": "Código que não roda tira a credibilidade do artigo inteiro."},
        {"k": "conceito", "pergunta": "Qual estrutura funciona para um artigo técnico curto?",
         "opcoes": ["Gancho, contexto, passos, resultado e lições", "Uma lista de bibliotecas", "Só o código, sem texto", "Uma introdução longa sobre a história da IA"],
         "correta": 0,
         "x": "O gancho segura o leitor; o resultado e as lições são o que ele leva embora."},
        {"k": "conceito", "pergunta": "Sobre o que escrever para ajudar os leitores?",
         "opcoes": ["Um problema real que você resolveu, com o que deu errado e os números do resultado", "Notícias que todo mundo já postou", "Uma lista de 100 ferramentas", "Opiniões sem exemplos"],
         "correta": 0,
         "x": "Os erros no caminho costumam ser a parte mais útil para quem lê."},
        {"k": "conceito", "pergunta": "Você usou IA para ajudar a escrever. O que fazer?",
         "opcoes": ["Revisar tudo, conferir os fatos e o código, e deixar no texto a sua experiência e a sua voz", "Publicar o texto gerado sem ler", "Pedir para a IA inventar resultados", "Copiar o texto de outra pessoa"],
         "correta": 0,
         "x": "O que torna o artigo valioso é a sua experiência real; os fatos e números precisam ser seus e verificados."},
        {"k": "conceito", "pergunta": "Onde publicar?",
         "opcoes": ["Onde está o seu público (LinkedIn, um blog, a comunidade), com o artigo completo num lugar que você controla", "Só em papel", "Num arquivo no seu computador", "Em lugar nenhum"],
         "correta": 0,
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
         "x": "Uma mensagem específica, mandada em um ou dois dias, transforma uma conversa de corredor em contato. A Carla ficou de fora porque o assunto não foi anotado: anote durante o evento."},
        {"k": "saida", "pergunta": "Com 2 horas por semana para comunidades, divididas entre 3, quanto tempo fica para cada uma?",
         "codigo": c('''
            horas_por_semana = 2
            comunidades = ["Python Brasil", "comunidade de dados local", "fórum de LLMs"]
            print(round(horas_por_semana * 60 / len(comunidades)), "min por comunidade")
         '''),
         "opcoes": ["40 min por comunidade", "120 min por comunidade", "2 min por comunidade", "6 min por comunidade"],
         "correta": 0,
         "x": "Poucas comunidades acompanhadas de perto valem mais que muitas olhadas de longe. Duas ou três é um bom número."},
        {"k": "conceito", "pergunta": "Qual atitude mais gera oportunidades numa comunidade?",
         "opcoes": ["Ajudar: responder dúvidas e compartilhar o que aprendeu; pedir vem depois", "Só divulgar o seu currículo", "Ficar em silêncio para sempre", "Pedir emprego em todos os grupos"],
         "correta": 0,
         "x": "Quem ajuda é lembrado quando surge uma vaga ou um projeto."},
        {"k": "conceito", "pergunta": "Depois de um evento, o ideal é:",
         "opcoes": ["Mandar mensagens às pessoas com quem conversou e compartilhar o que aprendeu", "Esquecer até o próximo", "Adicionar todo mundo sem mensagem", "Reclamar do evento"],
         "correta": 0,
         "x": "Preparar, conversar, conectar e compartilhar: o evento rende mais depois que acaba."},
        {"k": "conceito", "pergunta": "Quantas comunidades acompanhar de perto?",
         "opcoes": ["Duas ou três", "Todas as que existirem", "Nenhuma", "Pelo menos vinte"],
         "correta": 0,
         "x": "Com poucas, dá para participar de verdade e ser reconhecido."},
        {"k": "conceito", "pergunta": "Como se preparar para um meetup?",
         "opcoes": ["Ver a programação, escolher quem quer conhecer e ter uma apresentação curta de quem você é", "Chegar no fim", "Levar currículos impressos para todos", "Não se preparar"],
         "correta": 0,
         "x": "Uma frase pronta (\"estudo IA e estou fazendo um projeto de RAG para…\") facilita começar as conversas."},
        {"k": "conceito", "pergunta": "Você foi convidado para dar uma palestra curta (lightning talk) e acha que não sabe o suficiente. O que fazer?",
         "opcoes": ["Aceitar e falar de algo que você fez e aprendeu: experiência real interessa, mesmo de iniciante", "Recusar sempre", "Falar de algo que você nunca usou", "Copiar a palestra de alguém"],
         "correta": 0,
         "x": "Cinco minutos sobre um projeto seu ensinam muito, e fazem as pessoas virem conversar com você depois."},
        {"k": "conceito", "pergunta": "Numa comunidade online, como pedir ajuda?",
         "opcoes": ["Explicando o objetivo, o que tentou, o erro exato e um trecho mínimo de código", "\"Alguém ajuda?\"", "Mandando o projeto inteiro", "Marcando todos os administradores"],
         "correta": 0,
         "x": "Pergunta bem feita recebe resposta rápida, e muitas vezes você mesmo acha a solução ao escrevê-la."},
        {"k": "conceito", "pergunta": "Para que servem os eventos e meetups?",
         "opcoes": ["Aprender com casos reais, conhecer pessoas da área e descobrir oportunidades", "Só para ganhar brindes", "Para substituir o estudo", "Para nada"],
         "correta": 0,
         "x": "Muitas vagas circulam entre pessoas antes de serem anunciadas."},
        {"k": "conceito", "pergunta": "Depois de ajudar várias pessoas num fórum, o que você ganhou?",
         "opcoes": ["Aprendizado (explicar fixa o conteúdo), reputação e contatos", "Nada", "Só trabalho extra", "Menos tempo para estudar e nada mais"],
         "correta": 0,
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
         "x": "Escolha a certificação pela nuvem e pelas vagas que você quer, não pela moda. Uma pesquisa rápida nas vagas responde."},
        {"k": "saida", "pergunta": "Um plano de estudos para a certificação, com 70% do tempo em prática. Quantas horas no total, e quantas construindo?",
         "codigo": c('''
            semanas, horas_por_semana = 8, 6
            pratica = 0.7
            print(semanas * horas_por_semana, round(semanas * horas_por_semana * pratica), "horas construindo")
         '''),
         "opcoes": ["48 34 horas construindo", "48 14 horas construindo", "14 48 horas construindo", "8 6 horas construindo"],
         "correta": 0,
         "x": "Estude construindo: subir uma API na nuvem ensina mais (e fica no portfólio) do que decorar simulados."},
        {"k": "conceito", "pergunta": "Certificações substituem projetos?",
         "opcoes": ["Não: são um complemento; o portfólio mostra o que você sabe fazer", "Sim, sempre", "Só as mais caras", "Sim, se forem muitas"],
         "correta": 0,
         "x": "A certificação diz que você estudou; o projeto mostra que você faz."},
        {"k": "conceito", "pergunta": "Como escolher uma certificação?",
         "opcoes": ["Pela nuvem e pelas ferramentas que aparecem nas vagas que você quer", "Pela mais famosa nas redes", "Pela mais barata, sempre", "Por sorteio"],
         "correta": 0,
         "x": "Uma certificação da nuvem que a empresa usa conversa direto com a vaga."},
        {"k": "conceito", "pergunta": "Qual a melhor forma de estudar para uma certificação técnica?",
         "opcoes": ["Praticar com projetos reais na plataforma e usar os simulados para achar as lacunas", "Decorar as respostas dos simulados", "Só assistir às aulas", "Fazer a prova sem estudar"],
         "correta": 0,
         "x": "Os simulados mostram o que falta; a prática faz o conhecimento ficar."},
        {"k": "conceito", "pergunta": "Quando uma certificação vale mais a pena?",
         "opcoes": ["Quando as vagas da sua área pedem, ou para organizar o estudo de uma nuvem que você vai usar", "Sempre, para qualquer pessoa", "Nunca", "Só para quem já é sênior"],
         "correta": 0,
         "x": "Ela organiza o estudo e passa no filtro de algumas vagas; não é um fim em si."},
        {"k": "conceito", "pergunta": "Você tem pouco tempo: um projeto completo na nuvem ou mais uma certificação?",
         "opcoes": ["O projeto, de preferência usando os serviços da certificação que você pretende fazer depois", "A certificação, sempre", "Nenhum dos dois", "Três certificações ao mesmo tempo"],
         "correta": 0,
         "x": "O projeto serve de prática para a prova e ainda entra no portfólio: o tempo rende duas vezes."},
        {"k": "conceito", "pergunta": "Como mostrar uma certificação no perfil?",
         "opcoes": ["Na seção de certificações, com o link de verificação, citando o projeto em que você aplicou o conteúdo", "Só no título do LinkedIn, em letras maiúsculas", "Escondida", "Repetida em todos os posts"],
         "correta": 0,
         "x": "O link de verificação dá credibilidade; o projeto mostra o uso real."},
        {"k": "conceito", "pergunta": "Certificações de nuvem costumam ter validade. O que isso significa?",
         "opcoes": ["Precisam ser renovadas depois de alguns anos, porque os serviços mudam", "Valem para sempre", "Expiram em uma semana", "Só valem no país onde foram feitas"],
         "correta": 0,
         "x": "A nuvem muda rápido; a renovação garante que o conhecimento está atualizado."},
        {"k": "conceito", "pergunta": "Para quem vai trabalhar com ML numa nuvem específica, qual certificação faz mais sentido?",
         "opcoes": ["A de ML ou de IA da própria nuvem, depois de praticar os serviços dela", "Uma certificação de outra área, sem relação", "Nenhuma, nunca", "Todas as da nuvem ao mesmo tempo"],
         "correta": 0,
         "x": "Combine a certificação com o trabalho que você quer fazer, e pratique antes da prova."},
    ],
}
