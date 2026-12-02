# -*- coding: utf-8 -*-
"""
Treino · IA, Fase 6 (produção e carreira), parte 1: de "Docker" a "Design de sistemas de ML e LLM (entrevistas)".

Questões de marcar para fixar cada aula (formato em treino_js.py). Toda questão de código é conferida rodando
o Python de verdade (python -X utf8 treino.py): o gabarito é o que o programa mostra na tela.
Docker, FastAPI, nuvem e MLflow aparecem em "versões de brinquedo" que imitam a ideia em Python puro, e nas
questões de conceito, com o código (Dockerfile, rotas) à mostra.
"""
import textwrap


def c(s):
    """Código: tira a quebra de linha do começo e a indentação comum."""
    return textwrap.dedent(s).strip("\n")


# Aulas de carreira: o treino é quase todo de situação (conceito), com um pouco de código para conferir.
SEM_CODIGO = {
    "3 a 5 projetos documentados no GitHub",
    "READMEs com problema, solução e resultados",
    "Perfil ativo no LinkedIn e Kaggle",
    "Inglês técnico",
}

TREINO = {
    # ------------------------------------------------------------------ Docker
    "Docker": [
        {"k": "saida", "pergunta": "No Docker, mudar uma camada refaz ela e todas as seguintes. Você só editou o código da aplicação. Quantos passos vêm do cache?",
         "codigo": c('''
            passos = ["FROM python:3.12-slim", "COPY requirements.txt .", "RUN pip install -r requirements.txt", "COPY . .", 'CMD ["python", "app.py"]']
            mudou = "COPY . ."            # você só editou o código
            refaz = passos[passos.index(mudou):]
            print(len(passos) - len(refaz), "do cache;", len(refaz), "refeitos")
         '''),
         "opcoes": ["3 do cache; 2 refeitos", "0 do cache; 5 refeitos", "4 do cache; 1 refeitos", "2 do cache; 3 refeitos"],
         "correta": 0,
         "porques": ["", "Os passos antes do que mudou vêm do cache.", "O CMD, depois do COPY, também é refeito.", "COPY . . está na posição 3: 3 do cache."],
         "passos": ["COPY . . está na posição 3.",
                    "Refaz dele em diante: COPY e CMD = 2.",
                    "Cache: 5 − 2 = 3."],
         "x": "Como o requirements.txt foi copiado antes do código, a instalação das dependências (o passo lento) vem do cache. Mudar o código não reinstala nada."},
        {"k": "saida", "pergunta": "Agora o código é copiado antes de instalar as dependências. Ao editar só o código, a instalação é refeita?",
         "codigo": c('''
            passos = ["FROM python:3.12-slim", "COPY . .", "RUN pip install -r requirements.txt", 'CMD ["python", "app.py"]']
            mudou = "COPY . ."
            refaz = passos[passos.index(mudou):]
            print("RUN pip install -r requirements.txt" in refaz)
         '''),
         "opcoes": ["True", "False", "ValueError", "None"],
         "correta": 0,
         "porques": ["", "A instalação vem depois do COPY . .: é refeita.", "COPY . . está na lista.", "<code>in</code> devolve True ou False."],
         "passos": ["COPY . . está na posição 1.",
                    "Refaz dele em diante, incluindo o pip install.",
                    "Sai <code>True</code>."],
         "x": "Com COPY . . antes do pip install, qualquer mudança no código invalida a camada da instalação, e cada build reinstala tudo. Copie primeiro o requirements.txt, instale e só depois copie o código."},
        {"k": "saida", "pergunta": "Uma imagem e três contêineres rodando a partir dela. Quantas imagens diferentes, e quantos contêineres?",
         "codigo": c('''
            imagem = {"nome": "minha-api:1.0", "camadas": 5}
            conteineres = [{"imagem": imagem["nome"], "porta": p} for p in [8001, 8002, 8003]]
            print(len({c["imagem"] for c in conteineres}), len(conteineres))
         '''),
         "opcoes": ["1 3", "3 3", "3 1", "1 1"],
         "correta": 0,
         "porques": ["", "Os 3 contêineres vêm da mesma imagem.", "Está invertido.", "São 3 contêineres."],
         "passos": ["Uma imagem só: minha-api:1.0.",
                    "Três contêineres, um por porta.",
                    "Sai <code>1 3</code>."],
         "x": "A imagem é a receita (pronta e imutável); o contêiner é uma execução dela. Da mesma imagem saem quantos contêineres você quiser."},
        {"k": "saida", "pergunta": "O .dockerignore diz o que não entra na imagem no COPY . . (aqui, simulado com fnmatch). O que é copiado?",
         "codigo": c('''
            import fnmatch
            arquivos = [".env", "app.py", "requirements.txt", "dados/treino.csv", ".git/config"]
            ignorar = [".env", ".git/*", "dados/*"]
            copiados = [a for a in arquivos if not any(fnmatch.fnmatch(a, p) for p in ignorar)]
            print(copiados)
         '''),
         "opcoes": ["['app.py', 'requirements.txt']", "['.env', 'app.py', 'requirements.txt']", "['app.py']", "['.env', 'app.py', 'requirements.txt', 'dados/treino.csv', '.git/config']"],
         "correta": 0,
         "porques": ["", "O .env está na lista de ignorar.", "requirements.txt não é ignorado.", "Três arquivos são ignorados."],
         "passos": [".env, .git/config e dados/treino.csv casam com os padrões.",
                    "Ficam app.py e requirements.txt.",
                    "Sai <code>['app.py', 'requirements.txt']</code>."],
         "x": "O .env (com segredos), o .git e os dados brutos ficam de fora: a imagem fica menor e não vaza nada. Segredos entram só na hora de rodar."},
        {"k": "lacuna", "pergunta": "Complete a ordem que aproveita o cache: as dependências são instaladas antes de copiar o código.",
         "codigo": c('''
            passos = ["FROM python:3.12-slim", "COPY requirements.txt .", "____", "COPY . ."]
            print(passos.index("RUN pip install -r requirements.txt") < passos.index("COPY . ."))
         '''),
         "opcoes": ["RUN pip install -r requirements.txt", "EXPOSE 8000", "WORKDIR /app", "ENV PORTA=8000"], "correta": 0, "saida": "True",
         "porques": ["", "Sem o pip install na lista, o <code>index</code> não o acha: ValueError.", "Sem o pip install na lista: ValueError.", "Sem o pip install na lista: ValueError."],
         "passos": ["O espaço vazio precisa ser o pip install.",
                    "Ele fica na posição 2; COPY . ., na 3.",
                    "2 &lt; 3: <code>True</code>."],
         "x": "As dependências mudam pouco; o código muda toda hora. O que muda menos vem primeiro."},
        {"k": "lacuna", "pergunta": "Em <code>docker run -p 8080:8000</code>, a porta da máquina vem antes da porta do contêiner. Complete para separar as duas.",
         "codigo": c('''
            mapeamento = "8080:8000"          # docker run -p 8080:8000
            porta_maquina, porta_conteiner = mapeamento.____(":")
            print(porta_maquina, porta_conteiner)
         '''),
         "opcoes": ["split", "strip", "join", "find"], "correta": 0, "saida": "8080 8000",
         "porques": ["", "<code>strip(\":\")</code> mantém o texto inteiro: não dá para separar em dois.", "<code>join</code> devolve \":\": não dá dois valores.", "<code>find</code> devolve um número: TypeError."],
         "passos": ["<code>split(\":\")</code> separa em [\"8080\", \"8000\"].",
                    "Primeiro a máquina, depois o contêiner.",
                    "Sai <code>8080 8000</code>."],
         "x": "Você acessa localhost:8080 na sua máquina, e o Docker leva até a porta 8000 dentro do contêiner, onde a API escuta."},
        {"k": "erro", "pergunta": "O arquivo .env, com os segredos, não deveria entrar na imagem. Em qual linha está o erro?",
         "codigo": c('''
            import fnmatch
            arquivos = [".env", "app.py"]
            ignorar = [".git/*"]
            copiados = [a for a in arquivos if not any(fnmatch.fnmatch(a, p) for p in ignorar)]
            print(copiados)
         '''),
         "linha": 3, "correcao": 'ignorar = [".git/*", ".env"]', "saida": "['app.py']",
         "passos": ["Na linha 3, o .env não está na lista: é copiado.",
                    "Acrescente \".env\".",
                    "Sai <code>['app.py']</code>."],
         "x": "Sem o .env no .dockerignore, o COPY . . leva os segredos para dentro da imagem, e eles ficam lá para sempre, nas camadas."},
        {"k": "erro", "pergunta": "Dentro do contêiner, a API precisa escutar em todas as interfaces para receber conexões de fora. Em qual linha está o erro?",
         "codigo": c('''
            host = "127.0.0.1"
            acessivel_de_fora = host == "0.0.0.0"
            print("ok" if acessivel_de_fora else "a API só aceita conexões de dentro do contêiner")
         '''),
         "linha": 1, "correcao": 'host = "0.0.0.0"', "saida": "ok",
         "passos": ["Na linha 1, 127.0.0.1 só aceita conexões de dentro do contêiner.",
                    "0.0.0.0 escuta em todas as interfaces.",
                    "Sai <code>ok</code>."],
         "x": "Um erro clássico: o uvicorn escutando em 127.0.0.1 só atende de dentro do próprio contêiner. Use <code>--host 0.0.0.0</code>."},
        {"k": "conceito", "pergunta": "Por que o requirements.txt é copiado antes do resto do código?",
         "codigo": c('''
            FROM python:3.12-slim
            WORKDIR /app
            COPY requirements.txt .
            RUN pip install --no-cache-dir -r requirements.txt
            COPY . .
            CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
         '''),
         "opcoes": ["Para a instalação das dependências vir do cache quando só o código muda", "Porque o Docker exige essa ordem", "Para a imagem ficar mais segura", "Para o pip rodar mais rápido em qualquer caso"],
         "correta": 0,
         "porques": ["", "O Docker aceita qualquer ordem.", "A ordem não muda a segurança.", "O pip não fica mais rápido; ele deixa de rodar."],
         "passos": ["Cada passo é uma camada com cache.",
                    "Se só o código muda, a camada do pip install continua válida."],
         "x": "Base, dependências, código e comando, nessa ordem: o build que levaria minutos leva segundos."},
        {"k": "conceito", "pergunta": "O que é um contêiner?",
         "opcoes": ["Uma execução isolada de uma imagem, com a aplicação e tudo de que ela precisa", "Uma máquina virtual completa com outro sistema operacional", "Um arquivo de configuração", "Um repositório do GitHub"],
         "correta": 0,
         "porques": ["", "Contêiner não traz outro sistema operacional inteiro.", "A configuração é o Dockerfile.", "Repositório é outra coisa."],
         "passos": ["A imagem é a receita.",
                    "O contêiner é uma execução isolada dela."],
         "x": "Contêineres compartilham o núcleo do sistema da máquina, por isso sobem em segundos e rodam igual em qualquer lugar."},
    ],

    # ------------------------------------------------------------------ FastAPI
    "FastAPI e criação de APIs": [
        {"k": "saida", "pergunta": "Um roteador de brinquedo, no estilo do <code>@app.get(\"/saude\")</code>: o decorador registra a função para o caminho. O que aparece?",
         "codigo": c('''
            rotas = {}

            def get(caminho):
                def registrar(func):
                    rotas[("GET", caminho)] = func
                    return func
                return registrar

            @get("/saude")
            def saude():
                return {"status": "ok"}

            print(rotas[("GET", "/saude")](), list(rotas))
         '''),
         "opcoes": ["{'status': 'ok'} [('GET', '/saude')]", "{'status': 'ok'} []", "None [('GET', '/saude')]", "saude [('GET', '/saude')]"],
         "correta": 0,
         "porques": ["", "O decorador registra a rota.", "A função devolve o dicionário.", "O print chama a função."],
         "passos": ["O decorador guarda a função em rotas[(\"GET\", \"/saude\")].",
                    "Chamando-a: {'status': 'ok'}.",
                    "A lista de rotas tem uma chave."],
         "x": "É o que o FastAPI faz por trás: o decorador liga método e caminho a uma função. A rota /saude é a que o monitoramento chama para saber se a API está de pé."},
        {"k": "saida", "pergunta": "Imitando a validação do corpo com Pydantic. O que aparece para um pedido válido e para um inválido?",
         "codigo": c('''
            def validar(corpo):
                erros = []
                if not isinstance(corpo.get("area"), (int, float)) or corpo["area"] <= 0:
                    erros.append("area: precisa ser um número maior que 0")
                if not isinstance(corpo.get("quartos"), int):
                    erros.append("quartos: precisa ser inteiro")
                return (422, erros) if erros else (200, "ok")

            print(validar({"area": 70, "quartos": 2}), validar({"area": -5, "quartos": "dois"}))
         '''),
         "opcoes": ["(200, 'ok') (422, ['area: precisa ser um número maior que 0', 'quartos: precisa ser inteiro'])", "(200, 'ok') (200, 'ok')", "(200, 'ok') (500, ['area: precisa ser um número maior que 0', 'quartos: precisa ser inteiro'])", "(422, 'ok') (200, 'ok')"],
         "correta": 0,
         "porques": ["", "O segundo pedido tem erros: 422.", "Dados inválidos são 422, e não 500.", "O primeiro é válido: 200."],
         "passos": ["Pedido 1: tudo certo, (200, 'ok').",
                    "Pedido 2: área negativa e quartos em texto.",
                    "Dois erros: (422, [...])."],
         "x": "Com Pydantic, o FastAPI recusa o pedido inválido antes de chegar à sua função e devolve 422, explicando cada campo. O seu código só recebe dados válidos."},
        {"k": "saida", "pergunta": "O modelo é carregado uma vez, quando a API sobe, e reaproveitado em cada pedido. Depois de 3 previsões, o que aparece?",
         "codigo": c('''
            cargas = 0

            def carregar_modelo():
                global cargas
                cargas += 1
                return lambda x: x * 2

            modelo = carregar_modelo()          # uma vez, ao subir a API

            def prever(x):
                return modelo(x)

            print([prever(i) for i in range(3)], cargas)
         '''),
         "opcoes": ["[0, 2, 4] 1", "[0, 2, 4] 3", "[0, 1, 2] 1", "[2, 4, 6] 1"],
         "correta": 0,
         "porques": ["", "O modelo é carregado uma vez só.", "O modelo dobra: 0, 2, 4.", "<code>range(3)</code> começa em 0."],
         "passos": ["O modelo é carregado uma vez: cargas = 1.",
                    "Previsões: 0, 2, 4.",
                    "Sai <code>[0, 2, 4] 1</code>."],
         "x": "Carregar o modelo a cada pedido pode levar segundos e gastar memória à toa. Carregue uma vez, fora da função da rota."},
        {"k": "saida", "pergunta": "Lendo os códigos HTTP de três respostas e contando os erros do servidor. O que aparece?",
         "codigo": c('''
            codigos = {200: "ok", 404: "não encontrado", 422: "dados inválidos", 500: "erro no servidor"}
            respostas = [200, 422, 500]
            print([codigos[c] for c in respostas], sum(c >= 500 for c in respostas))
         '''),
         "opcoes": ["['ok', 'dados inválidos', 'erro no servidor'] 1", "['ok', 'não encontrado', 'erro no servidor'] 1", "['ok', 'dados inválidos', 'erro no servidor'] 2", "['ok', 'ok', 'ok'] 0"],
         "correta": 0,
         "porques": ["", "422 é \"dados inválidos\".", "Só o 500 é ≥ 500.", "Os códigos são diferentes."],
         "passos": ["200 ok, 422 dados inválidos, 500 erro no servidor.",
                    "Erros de servidor (≥ 500): 1.",
                    "Sai a lista e <code>1</code>."],
         "x": "4xx: o problema está no pedido (quem chamou corrige). 5xx: o problema está na API (você corrige). Monitore os 5xx."},
        {"k": "lacuna", "pergunta": "Para enviar os dados de um imóvel e receber a previsão, a rota usa o método que leva um corpo JSON. Complete.",
         "codigo": c('''
            rotas = {("GET", "/saude"): "saude", ("POST", "/prever"): "prever"}
            print(rotas[("____", "/prever")])
         '''),
         "opcoes": ["POST", "GET", "PUT", "DELETE"], "correta": 0, "saida": "prever",
         "porques": ["", "(GET, /prever) não existe: KeyError.", "(PUT, /prever) não existe: KeyError.", "(DELETE, /prever) não existe: KeyError."],
         "passos": ["A rota de previsão é POST.",
                    "rotas[(\"POST\", \"/prever\")] = \"prever\".",
                    "Sai <code>prever</code>."],
         "x": "GET serve para consultar (sem corpo); POST, para enviar dados. O FastAPI lê o corpo JSON e valida com o modelo Pydantic."},
        {"k": "lacuna", "pergunta": "A API devolve o preço com duas casas decimais, em JSON. Complete.",
         "codigo": c('''
            import json
            preco = 412345.678
            resposta = {"preco_previsto": round(preco, ____)}
            print(json.dumps(resposta))
         '''),
         "opcoes": ["2", "0", "-3", "None"], "correta": 0, "saida": '{"preco_previsto": 412345.68}',
         "porques": ["", "0 casas: 412346.0.", "−3 arredonda para milhares.", "None arredonda para inteiro."],
         "passos": ["Duas casas: 412345.68.",
                    "O <code>json.dumps</code> gera o texto.",
                    "Sai <code>{\"preco_previsto\": 412345.68}</code>."],
         "x": "O FastAPI converte o dicionário devolvido em JSON sozinho; arredonde no servidor para não mandar casas decimais sem sentido."},
        {"k": "erro", "pergunta": "O modelo já foi carregado ao subir a API, mas cada previsão o carrega de novo. Em qual linha está o erro?",
         "codigo": c('''
            cargas = 0

            def carregar_modelo():
                global cargas
                cargas += 1
                return lambda x: x * 2

            modelo = carregar_modelo()

            def prever(x):
                return carregar_modelo()(x)

            print([prever(i) for i in range(3)], cargas)
         '''),
         "linha": 11, "correcao": "    return modelo(x)", "saida": "[0, 2, 4] 1",
         "passos": ["Na linha 11, cada previsão carrega o modelo de novo: 1 + 3 = 4 cargas.",
                    "Use o modelo já carregado.",
                    "Sai <code>[0, 2, 4] 1</code>."],
         "x": "Cada pedido pagaria o tempo de carregar o modelo. Use o objeto já carregado."},
        {"k": "erro", "pergunta": "Pela regra da API, um imóvel pode ter de 0 a 20 quartos (uma quitinete tem 0). Em qual linha está o erro?",
         "codigo": c('''
            def valida_quartos(q):
                return isinstance(q, int) and 0 < q <= 20

            print(valida_quartos(0))
         '''),
         "linha": 2, "correcao": "    return isinstance(q, int) and 0 <= q <= 20", "saida": "True",
         "passos": ["Na linha 2, <code>0 &lt; q</code> recusa o 0.",
                    "O limite inclui 0: <code>0 &lt;= q</code>.",
                    "Sai <code>True</code>."],
         "x": "No Pydantic, ge é \"maior ou igual\" e gt é \"maior que\". Um limite trocado recusa pedidos válidos com 422."},
        {"k": "conceito", "pergunta": "Se alguém mandar <code>{\"area\": \"grande\"}</code> para esta rota, o que acontece?",
         "codigo": c('''
            class Imovel(BaseModel):
                area: float = Field(gt=0)
                quartos: int = Field(ge=0, le=20)

            @app.post("/prever")
            def prever(imovel: Imovel):
                preco = modelo.predict([[imovel.area, imovel.quartos]])[0]
                return {"preco_previsto": round(float(preco), 2)}
         '''),
         "opcoes": ["O FastAPI devolve 422 com o erro de validação, sem chamar a função", "A função roda e quebra com 500", "O FastAPI converte \"grande\" em número", "A API desliga"],
         "correta": 0,
         "porques": ["", "A função nem é chamada.", "\"grande\" não vira número.", "A API continua de pé."],
         "passos": ["O FastAPI valida o corpo com o modelo Imovel.",
                    "\"grande\" não é float: 422, antes de chamar a função."],
         "x": "A validação acontece antes da sua função. A resposta 422 diz o campo e o motivo."},
        {"k": "conceito", "pergunta": "Onde ver a documentação automática da API?",
         "opcoes": ["Em /docs, que o FastAPI gera a partir das rotas e dos modelos Pydantic", "No README", "Em /saude", "Não existe documentação automática"],
         "correta": 0,
         "porques": ["", "O README não é gerado pelo FastAPI.", "/saude é uma rota sua.", "Existe: /docs."],
         "passos": ["O FastAPI lê as rotas e os modelos.",
                    "Com eles, monta a página /docs."],
         "x": "Em /docs dá para ver cada rota e testá-la no navegador, com os exemplos dos modelos."},
    ],

    # ------------------------------------------------------------------ Deploy
    "Deploy em nuvem (AWS, GCP ou Azure)": [
        {"k": "saida", "pergunta": "Pouco tráfego: uma VM sempre ligada contra um serviço que escala até zero e cobra só pelo tempo de uso. Quanto custa cada um por mês (valores de exemplo, em reais)?",
         "codigo": c('''
            horas_mes = 730
            vm_por_hora = 0.10                        # sempre ligada (valores de exemplo)
            pedidos, segundos_por_pedido, preco_por_segundo = 20_000, 0.5, 0.00002
            vm = horas_mes * vm_por_hora
            serverless = pedidos * segundos_por_pedido * preco_por_segundo
            print(round(vm, 2), round(serverless, 2))
         '''),
         "opcoes": ["73.0 0.2", "0.2 73.0", "73.0 73.0", "7.3 2.0"],
         "correta": 0,
         "porques": ["", "Está invertido.", "Os custos são bem diferentes.", "730 × 0.10 = 73, e não 7.3."],
         "passos": ["VM: 730 × 0.10 = 73.0.",
                    "Serverless: 20.000 × 0.5 × 0.00002 = 0.2.",
                    "Sai <code>73.0 0.2</code>."],
         "x": "Com tráfego baixo ou irregular, escalar até zero sai muito mais barato. O preço: o primeiro pedido depois de um tempo parado demora mais (a partida a frio)."},
        {"k": "saida", "pergunta": "Alertas de orçamento em 50%, 80% e 100%. Com 83 gastos de um orçamento de 100, quais já dispararam?",
         "codigo": c('''
            orcamento = 100.0
            gasto = 83.0
            alertas = [p for p in [0.5, 0.8, 1.0] if gasto >= orcamento * p]
            print([f"{int(p * 100)}%" for p in alertas])
         '''),
         "opcoes": ["['50%', '80%']", "['50%']", "['50%', '80%', '100%']", "[]"],
         "correta": 0,
         "porques": ["", "83 também passa de 80.", "83 não chega a 100.", "83 passa de 50."],
         "passos": ["50% = 50: passou.",
                    "80% = 80: passou.",
                    "100% = 100: não."],
         "x": "Configure o alerta de orçamento antes de qualquer outra coisa: um serviço esquecido ligado (ou uma GPU) pode gerar uma conta enorme."},
        {"k": "saida", "pergunta": "O arquivo do modelo fica num armazenamento de objetos (S3, GCS ou Azure Blob), com a versão no caminho. O que aparece?",
         "codigo": c('''
            balde, versao = "meus-modelos", "v3"
            caminho = f"s3://{balde}/precos/{versao}/modelo.joblib"
            print(caminho.split("/")[2], caminho.rsplit("/", 1)[-1])
         '''),
         "opcoes": ["meus-modelos modelo.joblib", "s3: modelo.joblib", "precos v3", "meus-modelos v3"],
         "correta": 0,
         "porques": ["", "Depois do split, a posição 0 é \"s3:\" e a 2 é o balde.", "A posição 2 é o balde.", "O último pedaço é o arquivo."],
         "passos": ["split(\"/\"): ['s3:', '', 'meus-modelos', 'precos', 'v3', 'modelo.joblib'].",
                    "Posição 2: meus-modelos.",
                    "Último: modelo.joblib."],
         "x": "O modelo não vai para o Git: fica num balde, versionado, e a aplicação baixa a versão certa ao subir."},
        {"k": "saida", "pergunta": "Escala automática: cada instância aguenta 10 pedidos por segundo, com mínimo de 1 e máximo de 4. Com 45 pedidos por segundo, quantas instâncias?",
         "codigo": c('''
            import math
            pedidos_por_segundo, capacidade_por_instancia = 45, 10
            minimo, maximo = 1, 4
            instancias = min(maximo, max(minimo, math.ceil(pedidos_por_segundo / capacidade_por_instancia)))
            print(instancias)
         '''),
         "opcoes": ["4", "5", "1", "45"],
         "correta": 0,
         "porques": ["", "O máximo é 4.", "45 pedidos pedem mais que 1.", "45 são os pedidos."],
         "passos": ["45 / 10 = 4.5 → 5 instâncias.",
                    "O máximo é 4.",
                    "Sai <code>4</code>."],
         "x": "Precisaria de 5, mas o máximo é 4: o limite protege o orçamento, e o excesso espera ou recebe erro. Escolha os limites olhando o custo e o tráfego esperado."},
        {"k": "lacuna", "pergunta": "Na nuvem, os segredos chegam como variáveis de ambiente (aqui, um dicionário faz o papel de os.environ). Complete.",
         "codigo": c('''
            ambiente = {"DATABASE_URL": "postgres://exemplo"}
            url = ambiente.____("DATABASE_URL", "")
            print(url.startswith("postgres"))
         '''),
         "opcoes": ["get", "keys", "items", "values"], "correta": 0, "saida": "True",
         "porques": ["", "<code>keys</code> não aceita argumentos: TypeError.", "<code>items</code> não aceita argumentos: TypeError.", "<code>values</code> não aceita argumentos: TypeError."],
         "passos": ["<code>get</code> lê a variável, com um padrão.",
                    "Vem \"postgres://exemplo\".",
                    "Sai <code>True</code>."],
         "x": "No código, nada de senha escrita: leia do ambiente, que o serviço da nuvem preenche a partir do cofre de segredos."},
        {"k": "lacuna", "pergunta": "O serviço desliga as instâncias depois de 15 minutos sem pedidos. Depois de 20 minutos parado, o próximo pedido pega uma partida a frio? Complete.",
         "codigo": c('''
            parado_min, limite_min = 20, 15
            partida_a_frio = parado_min ____ limite_min
            print(partida_a_frio)
         '''),
         "opcoes": [">", "<", "==", "<="], "correta": 0, "saida": "True",
         "porques": ["", "20 &lt; 15 é False.", "20 == 15 é False.", "20 &lt;= 15 é False."],
         "passos": ["Ficou parado 20 minutos.",
                    "Passou dos 15: desligou.",
                    "20 &gt; 15: <code>True</code>."],
         "x": "Na partida a frio, a instância precisa subir e carregar o modelo antes de responder. Se isso incomoda, mantenha uma instância mínima ligada (e pague por ela)."},
        {"k": "erro", "pergunta": "A chave deveria vir do ambiente (preenchido pelo cofre de segredos), e não do código. Em qual linha está o erro?",
         "codigo": c('''
            ambiente = {"CHAVE_API": "valor-do-cofre"}
            chave = "sk-colada-no-codigo"
            print(chave == ambiente["CHAVE_API"])
         '''),
         "linha": 2, "correcao": 'chave = ambiente["CHAVE_API"]', "saida": "True",
         "passos": ["Na linha 2, a chave está escrita no código.",
                    "Leia do ambiente: <code>ambiente[\"CHAVE_API\"]</code>.",
                    "Sai <code>True</code>."],
         "x": "Chave no código vai parar no Git e na imagem. Vinda do ambiente, ela pode ser trocada sem mexer no código."},
        {"k": "erro", "pergunta": "Com 120 gastos de um orçamento de 100, o programa deveria alertar. Em qual linha está o erro?",
         "codigo": c('''
            orcamento, gasto = 100.0, 120.0
            estourou = gasto < orcamento
            print("alerta!" if estourou else "dentro do orçamento")
         '''),
         "linha": 2, "correcao": "estourou = gasto > orcamento", "saida": "alerta!",
         "passos": ["Na linha 2, estoura quando gasta menos.",
                    "Estoura quando gasta mais: <code>&gt;</code>.",
                    "Sai <code>alerta!</code>."],
         "x": "Teste os seus alertas: um alerta que nunca dispara dá uma falsa sensação de segurança."},
        {"k": "conceito", "pergunta": "Qual a primeira coisa a configurar numa conta de nuvem?",
         "opcoes": ["Um alerta de orçamento (e a autenticação em dois fatores)", "Um cluster Kubernetes", "A maior GPU disponível", "Um domínio"],
         "correta": 0,
         "porques": ["", "Kubernetes vem bem depois, se vier.", "GPU grande sem alerta pode virar uma conta enorme.", "Domínio não protege a conta."],
         "passos": ["Um erro na nuvem pode custar caro.",
                    "O alerta de orçamento avisa antes."],
         "x": "Antes de subir qualquer coisa, garanta que um erro não vire uma conta enorme nem uma conta invadida."},
        {"k": "conceito", "pergunta": "Para uma API de ML com pouco tráfego, por onde começar?",
         "opcoes": ["Um contêiner gerenciado (como Cloud Run, App Runner ou Container Apps)", "Kubernetes com 10 nós", "Um servidor físico próprio", "O seu notebook pessoal ligado 24 horas"],
         "correta": 0,
         "porques": ["", "Kubernetes é complexo e caro para pouco tráfego.", "Servidor próprio dá trabalho e custa.", "Notebook pessoal não é servidor."],
         "passos": ["Com pouco tráfego, pague só pelo uso.",
                    "Um contêiner gerenciado escala até zero e cuida da infraestrutura."],
         "x": "VM e Kubernetes ficam para quando a escala ou o controle justificarem. Os conceitos se transferem entre AWS, GCP e Azure."},
    ],

    # ------------------------------------------------------------------ Testes
    "Testes e boas práticas de código": [
        {"k": "saida", "pergunta": "Testando uma função de limpeza de preços (no formato brasileiro) com alguns casos. O que aparece?",
         "codigo": c('''
            def limpar_preco(texto):
                return float(texto.replace(".", "").replace(",", ".").strip())

            casos = {"1.234,50": 1234.5, " 99,90 ": 99.9, "12.5": 12.5}
            print([limpar_preco(t) == esperado for t, esperado in casos.items()])
         '''),
         "opcoes": ["[True, True, False]", "[True, True, True]", "[False, False, False]", "[True, False, True]"],
         "correta": 0,
         "porques": ["", "\"12.5\" vira 125.", "Os dois primeiros funcionam.", "\" 99,90 \" funciona: o strip tira os espaços."],
         "passos": ["\"1.234,50\" → 1234.50 ✓.",
                    "\" 99,90 \" → 99.90 ✓.",
                    "\"12.5\" → \"125\" → 125 ✗."],
         "x": "O terceiro caso, no formato americano, vira 125: o teste mostra que a função não aceita esse formato. Melhor descobrir no teste do que no relatório."},
        {"k": "saida", "pergunta": "Teste de invariância: trocar o nome da pessoa não deveria mudar o sentimento previsto. O que aparece?",
         "codigo": c('''
            def modelo(texto):                  # um classificador de brinquedo
                return "positivo" if "ótimo" in texto else "negativo"

            pares = [("Ana achou o curso ótimo", "Bruno achou o curso ótimo"), ("O curso foi ótimo, disse Ana", "O curso foi ótimo, disse Carla")]
            print(all(modelo(a) == modelo(b) for a, b in pares))
         '''),
         "opcoes": ["True", "False", "positivo", "None"],
         "correta": 0,
         "porques": ["", "Trocar o nome não muda o resultado.", "<code>all</code> devolve True ou False.", "<code>all</code> devolve True ou False."],
         "passos": ["Todas as frases têm \"ótimo\".",
                    "Todas dão positivo.",
                    "Sai <code>True</code>."],
         "x": "Testes de comportamento conferem propriedades que o modelo deve respeitar (invariância, direção esperada), além da acurácia."},
        {"k": "saida", "pergunta": "Teste de direção: com o resto igual, mais área (ou mais quartos) deveria aumentar o preço previsto. O que aparece?",
         "codigo": c('''
            def preco(area, quartos):           # um modelo de brinquedo
                return 3000 * area + 10000 * quartos

            print(preco(80, 2) > preco(60, 2), preco(60, 3) > preco(60, 2))
         '''),
         "opcoes": ["True True", "True False", "False True", "False False"],
         "correta": 0,
         "porques": ["", "Mais quartos também aumentam o preço.", "Mais área aumenta o preço.", "As duas aumentam."],
         "passos": ["80 m² dá mais que 60 m²: True.",
                    "3 quartos dá mais que 2: True.",
                    "Sai <code>True True</code>."],
         "x": "Se um teste assim falhar, o modelo aprendeu algo estranho (ou há vazamento nos dados). É barato e pega surpresas antes da produção."},
        {"k": "saida", "pergunta": "Anotações de tipo, chamando a função com o tipo errado. O que aparece?",
         "codigo": c('''
            def dobro(x: int) -> int:
                return x * 2

            print(dobro("ab"), dobro.__annotations__["x"].__name__)
         '''),
         "opcoes": ["abab int", "TypeError", "ab ab int", "None int"],
         "correta": 0,
         "porques": ["", "O Python não confere o tipo na execução.", "\"ab\" × 2 é \"abab\", sem espaço.", "A função devolve um valor."],
         "passos": ["\"ab\" * 2 = \"abab\".",
                    "A anotação de x é int.",
                    "Sai <code>abab int</code>."],
         "x": "O Python não impede o tipo errado na execução: quem confere as anotações são ferramentas como o mypy (ou o editor), antes de rodar."},
        {"k": "lacuna", "pergunta": "Complete o teste: se a condição for falsa, o programa para com erro.",
         "codigo": c('''
            def media(xs):
                return sum(xs) / len(xs)

            ____ media([2, 4]) == 3
            print("passou")
         '''),
         "opcoes": ["assert", "return", "print", "if"], "correta": 0, "saida": "passou",
         "porques": ["", "<code>return</code> fora de função é erro de sintaxe.", "<code>print</code> sem parênteses é erro de sintaxe.", "<code>if</code> sem dois-pontos é erro de sintaxe."],
         "passos": ["<code>assert</code> confere a condição.",
                    "media([2, 4]) = 3: passa.",
                    "Sai <code>passou</code>."],
         "x": "Com o pytest, funções test_… cheias de assert viram uma suíte que roda inteira com um comando."},
        {"k": "lacuna", "pergunta": "Testando que a função recusa uma lista vazia com o erro certo. Complete.",
         "codigo": c('''
            def media(xs):
                if not xs:
                    raise ValueError("lista vazia")
                return sum(xs) / len(xs)

            try:
                media([])
            except ____ as e:
                print("erro esperado:", e)
         '''),
         "opcoes": ["ValueError", "TypeError", "KeyError", "IndexError"], "correta": 0, "saida": "erro esperado: lista vazia",
         "porques": ["", "O erro é ValueError: TypeError não o pega.", "KeyError não pega ValueError.", "IndexError não pega ValueError."],
         "passos": ["A lista vazia levanta ValueError.",
                    "O except precisa ser ValueError.",
                    "Sai <code>erro esperado: lista vazia</code>."],
         "x": "Teste também os caminhos de erro. No pytest: <code>with pytest.raises(ValueError):</code>."},
        {"k": "erro", "pergunta": "A função não deveria alterar a lista de quem a chamou. Em qual linha está o erro?",
         "codigo": c('''
            def mediana(xs):
                xs.sort()
                return xs[len(xs) // 2]

            dados = [3, 1, 2]
            print(mediana(dados), dados)
         '''),
         "linha": 2, "correcao": "    xs = sorted(xs)", "saida": "2 [3, 1, 2]",
         "passos": ["Na linha 2, <code>sort()</code> muda a lista de quem chamou.",
                    "<code>sorted</code> cria outra.",
                    "Sai <code>2 [3, 1, 2]</code>."],
         "x": "<code>sort()</code> ordena no lugar e muda os dados de quem chamou: um efeito colateral que confunde. <code>sorted()</code> devolve uma lista nova. Um teste que confere a entrada depois pega isso."},
        {"k": "erro", "pergunta": "Com zero pedidos no dia, a taxa de acerto deveria ser 0.0, e não um erro. Em qual linha está o erro?",
         "codigo": c('''
            def taxa(acertos, total):
                return acertos / total

            print(taxa(0, 0))
         '''),
         "linha": 2, "correcao": "    return acertos / total if total else 0.0", "saida": "0.0",
         "passos": ["Na linha 2, 0 / 0 dá ZeroDivisionError.",
                    "Com total zero, devolva 0.0.",
                    "Sai <code>0.0</code>."],
         "x": "Dias sem dados, listas vazias e valores nulos: os casos de borda são os que derrubam pipelines de madrugada. Escreva um teste para cada um."},
        {"k": "conceito", "pergunta": "Onde deve ficar a lógica reutilizável do projeto?",
         "opcoes": ["Em módulos .py (como src/), com testes; notebooks só para explorar", "Copiada em cada notebook", "Num único arquivo gigante", "No README"],
         "correta": 0,
         "porques": ["", "Cópias se desencontram.", "Um arquivo gigante é difícil de testar.", "README é documentação."],
         "passos": ["Código em módulos pode ser importado e testado.",
                    "Notebook fica para explorar."],
         "x": "Notebook é ótimo para explorar e péssimo para reaproveitar: código em módulo pode ser importado, testado e revisado."},
        {"k": "conceito", "pergunta": "O que o ruff faz?",
         "opcoes": ["Aponta problemas e formata o código Python (linter e formatador), muito rápido", "Treina modelos", "Roda a API", "Versiona dados"],
         "correta": 0,
         "porques": ["", "Não treina modelos.", "Não roda APIs.", "Não versiona dados."],
         "passos": ["O ruff procura problemas no código.",
                    "E também formata, muito rápido."],
         "x": "Com o pre-commit, o ruff e os testes rodam sozinhos antes de cada commit."},
    ],

    # ------------------------------------------------------------------ Erros e logs
    "Erros, tentativas e logs em produção": [
        {"k": "saida", "pergunta": "Quais erros vale a pena tentar de novo? O que aparece?",
         "codigo": c('''
            temporarios = {429, 500, 502, 503, 504}
            for codigo in [400, 401, 429, 503]:
                print(codigo, "tentar de novo" if codigo in temporarios else "corrigir")
         '''),
         "opcoes": ["400 corrigir\n401 corrigir\n429 tentar de novo\n503 tentar de novo", "400 tentar de novo\n401 tentar de novo\n429 tentar de novo\n503 tentar de novo", "400 corrigir\n401 corrigir\n429 corrigir\n503 tentar de novo", "400 tentar de novo\n401 corrigir\n429 tentar de novo\n503 corrigir"],
         "correta": 0,
         "porques": ["", "400 e 401 não melhoram tentando de novo.", "429 é temporário.", "400 não é temporário; 503 é."],
         "passos": ["400 e 401 não estão nos temporários: corrigir.",
                    "429 e 503 estão: tentar de novo.",
                    "Uma linha por código."],
         "x": "429 (limite) e 5xx (servidor sobrecarregado) costumam passar sozinhos. 400 (pedido mal formado) e 401 (sem autorização) vão falhar igual: corrija a causa."},
        {"k": "saida", "pergunta": "Três tentativas com espera crescente, e o servidor continua fora. O que aparece?",
         "codigo": c('''
            respostas = iter([503, 503, 503, 503])
            esperas = []
            for tentativa in range(3):
                status = next(respostas)
                if status == 200:
                    break
                esperas.append(2 ** tentativa)
            print(status, esperas)
         '''),
         "opcoes": ["503 [1, 2, 4]", "200 [1, 2]", "503 [1, 2, 4, 8]", "503 [2, 4, 8]"],
         "correta": 0,
         "porques": ["", "O servidor nunca responde 200.", "O laço roda 3 vezes, e não 4.", "A primeira espera é 2⁰ = 1."],
         "passos": ["3 tentativas, todas 503.",
                    "Esperas: 2⁰, 2¹, 2².",
                    "Sai <code>503 [1, 2, 4]</code>."],
         "x": "O limite de tentativas impede um laço sem fim. Depois da última, registre o erro e avise quem chamou, em vez de travar."},
        {"k": "saida", "pergunta": "Com o nível do log em WARNING, quais mensagens são registradas?",
         "codigo": c('''
            import io
            import logging
            saida = io.StringIO()
            log = logging.getLogger("demo_niveis")
            log.handlers.clear()
            log.addHandler(logging.StreamHandler(saida))
            log.setLevel(logging.WARNING)
            log.propagate = False
            log.debug("detalhe")
            log.info("início")
            log.warning("disco quase cheio")
            log.error("falhou ao salvar")
            print(saida.getvalue().splitlines())
         '''),
         "opcoes": ["['disco quase cheio', 'falhou ao salvar']", "['detalhe', 'início', 'disco quase cheio', 'falhou ao salvar']", "['falhou ao salvar']", "[]"],
         "correta": 0,
         "porques": ["", "DEBUG e INFO ficam abaixo de WARNING.", "WARNING também passa.", "WARNING e ERROR passam."],
         "passos": ["O nível é WARNING.",
                    "Passam WARNING e ERROR.",
                    "Sai <code>['disco quase cheio', 'falhou ao salvar']</code>."],
         "x": "DEBUG < INFO < WARNING < ERROR < CRITICAL. Em produção, o nível costuma ficar em INFO ou WARNING; para investigar, baixa para DEBUG."},
        {"k": "saida", "pergunta": "Dentro do except, <code>log.exception</code> registra a mensagem e o erro completo. Qual a primeira e a última linha do registro?",
         "codigo": c('''
            import io
            import logging
            saida = io.StringIO()
            log = logging.getLogger("demo_excecao")
            log.handlers.clear()
            log.addHandler(logging.StreamHandler(saida))
            log.propagate = False
            try:
                1 / 0
            except ZeroDivisionError:
                log.exception("falha ao calcular a taxa")
            linhas = saida.getvalue().splitlines()
            print(linhas[0], "|", linhas[-1])
         '''),
         "opcoes": ["falha ao calcular a taxa | ZeroDivisionError: division by zero", "falha ao calcular a taxa | falha ao calcular a taxa", "ZeroDivisionError: division by zero | falha ao calcular a taxa", "falha ao calcular a taxa | None"],
         "correta": 0,
         "porques": ["", "A última linha é a do erro.", "Está invertido.", "O traceback é registrado."],
         "passos": ["Primeira linha: a mensagem.",
                    "Depois vem o traceback.",
                    "Última: ZeroDivisionError: division by zero."],
         "x": "Junto da mensagem vem o traceback inteiro: dá para saber onde e por que quebrou, sem precisar reproduzir o erro."},
        {"k": "lacuna", "pergunta": "Complete para registrar as mensagens de INFO para cima, sem os detalhes de DEBUG.",
         "codigo": c('''
            import logging
            log = logging.getLogger("demo_lacuna")
            log.setLevel(logging.____)
            print(log.isEnabledFor(logging.INFO), log.isEnabledFor(logging.DEBUG))
         '''),
         "opcoes": ["INFO", "DEBUG", "WARNING", "ERROR"], "correta": 0, "saida": "True False",
         "porques": ["", "DEBUG deixa passar o DEBUG.", "WARNING esconde o INFO.", "ERROR esconde o INFO."],
         "passos": ["Com INFO, passam INFO e acima.",
                    "DEBUG fica de fora.",
                    "Sai <code>True False</code>."],
         "x": "O nível é um filtro: tudo do nível escolhido para cima passa."},
        {"k": "lacuna", "pergunta": "Espera crescente com um pouco de aleatoriedade (jitter), para os clientes não voltarem todos juntos. Complete.",
         "codigo": c('''
            import random
            rng = random.Random(0)
            esperas = [round(2 ** t + rng.____(0, 1), 2) for t in range(3)]
            print(len(esperas), all(2 ** t <= e <= 2 ** t + 1 for t, e in enumerate(esperas)))
         '''),
         "opcoes": ["uniform", "choice", "shuffle", "sample"], "correta": 0, "saida": "3 True",
         "porques": ["", "<code>choice</code> recebe uma lista, e não dois números: TypeError.", "<code>shuffle</code> recebe uma lista: TypeError.", "<code>sample</code> recebe uma lista e um tamanho: TypeError."],
         "passos": ["<code>uniform(0, 1)</code> sorteia um número entre 0 e 1.",
                    "Cada espera fica entre 2ᵗ e 2ᵗ + 1.",
                    "Sai <code>3 True</code>."],
         "x": "Sem jitter, mil clientes que falharam juntos tentam de novo juntos, e derrubam o servidor outra vez."},
        {"k": "erro", "pergunta": "Um erro 400 (pedido mal formado) não melhora tentando de novo. Em qual linha está o erro?",
         "codigo": c('''
            temporarios = {429, 503}
            status = 400
            tentar_de_novo = status in temporarios or status >= 400
            print(tentar_de_novo)
         '''),
         "linha": 3, "correcao": "tentar_de_novo = status in temporarios", "saida": "False",
         "passos": ["Na linha 3, o <code>or status &gt;= 400</code> faz todo erro 4xx ser repetido.",
                    "Só os temporários (429, 503) devem ser repetidos.",
                    "400 não está: <code>False</code>."],
         "x": "Repetir um erro permanente só gasta tempo e cota. Classifique o erro antes de decidir."},
        {"k": "erro", "pergunta": "O log nunca deveria conter a chave da API. Em qual linha está o erro?",
         "codigo": c('''
            import io
            import logging
            saida = io.StringIO()
            log = logging.getLogger("demo_segredo")
            log.handlers.clear()
            log.addHandler(logging.StreamHandler(saida))
            log.propagate = False
            chave = "sk-teste-999"
            log.warning("chamando a API com a chave %s", chave)
            print("sk-" in saida.getvalue())
         '''),
         "linha": 9, "correcao": 'log.warning("chamando a API")', "saida": "False",
         "passos": ["Na linha 9, a chave entra no texto do log.",
                    "Registre só a etapa.",
                    "Sem \"sk-\": <code>False</code>."],
         "x": "Logs circulam por ferramentas e pessoas. Registre o que ajuda a diagnosticar (etapa, tempo, código do erro), nunca segredos ou dados pessoais."},
        {"k": "conceito", "pergunta": "O que é backoff exponencial?",
         "opcoes": ["Esperar cada vez mais entre as tentativas (1, 2, 4, 8 segundos…), até um limite", "Tentar de novo na hora, sem parar", "Desistir na primeira falha", "Aumentar o tamanho do pedido"],
         "correta": 0,
         "porques": ["", "Tentar sem parar congestiona o serviço.", "Desistir na hora perde erros que passariam.", "O tamanho do pedido não muda."],
         "passos": ["A espera dobra a cada tentativa: 1, 2, 4, 8…",
                    "Até um limite de tentativas."],
         "x": "Esperas crescentes dão tempo para o serviço se recuperar sem piorar o congestionamento."},
        {"k": "conceito", "pergunta": "Por que usar o módulo logging em vez de print?",
         "opcoes": ["Tem níveis, horário e destino configuráveis, e dá para filtrar sem mudar o código", "Porque print não funciona em produção", "Porque logging é sempre mais rápido", "Não há diferença"],
         "correta": 0,
         "porques": ["", "O print funciona; só é limitado.", "A vantagem não é velocidade.", "Há diferença: níveis e destino."],
         "passos": ["O logging tem níveis (DEBUG, INFO, WARNING…).",
                    "Dá para mudar o que aparece sem mexer no código."],
         "x": "Com níveis, o mesmo código registra pouco em produção e muito quando você precisa investigar."},
    ],

    # ------------------------------------------------------------------ Versionamento
    "Versionamento de dados e modelos": [
        {"k": "saida", "pergunta": "O hash de um arquivo funciona como uma impressão digital. Comparando duas versões que diferem num único número, o que aparece?",
         "codigo": c('''
            import hashlib

            def h(conteudo):
                return hashlib.sha256(conteudo).hexdigest()[:8]

            v1 = b"id,preco\\n1,100\\n2,200\\n"
            v2 = b"id,preco\\n1,100\\n2,201\\n"
            print(h(v1) == h(v1), h(v1) == h(v2))
         '''),
         "opcoes": ["True False", "True True", "False False", "False True"],
         "correta": 0,
         "porques": ["", "Um número diferente muda o hash.", "O mesmo conteúdo dá o mesmo hash.", "Está invertido."],
         "passos": ["v1 com v1: mesmo conteúdo, mesmo hash: True.",
                    "v1 com v2: um número muda o hash: False.",
                    "Sai <code>True False</code>."],
         "x": "Qualquer mudança, por menor que seja, muda o hash. O DVC usa hashes assim para saber qual versão dos dados gerou cada modelo."},
        {"k": "saida", "pergunta": "A linhagem de um modelo: de que código, dados e parâmetros ele saiu. O que aparece?",
         "codigo": c('''
            linhagem = {"modelo": "precos-v3", "codigo": "commit a1b2c3", "dados": "sha256 9f8e7d", "params": {"max_depth": 6}}
            print(sorted(linhagem), linhagem["params"]["max_depth"])
         '''),
         "opcoes": ["['codigo', 'dados', 'modelo', 'params'] 6", "['modelo'] 6", "['codigo', 'dados', 'modelo', 'params'] None", "['params'] 6"],
         "correta": 0,
         "porques": ["", "<code>sorted</code> lista as 4 chaves.", "max_depth existe: 6.", "São 4 chaves."],
         "passos": ["Chaves em ordem: codigo, dados, modelo, params.",
                    "params[\"max_depth\"] = 6.",
                    "Sai <code>['codigo', 'dados', 'modelo', 'params'] 6</code>."],
         "x": "Modelo = código + dados + parâmetros. Com os três versionados, dá para refazer qualquer modelo e explicar de onde veio cada previsão."},
        {"k": "saida", "pergunta": "Um arquivo de dados de 500 MB, alterado e commitado 10 vezes. Quanto o histórico do Git carrega?",
         "codigo": c('''
            tamanho_mb, versoes = 500, 10
            print(tamanho_mb * versoes / 1000, "GB no histórico do Git")
         '''),
         "opcoes": ["5.0 GB no histórico do Git", "0.5 GB no histórico do Git", "50.0 GB no histórico do Git", "500.0 GB no histórico do Git"],
         "correta": 0,
         "porques": ["", "0.5 GB é uma versão só.", "50 GB seria 100 versões.", "500 GB seria mil versões."],
         "passos": ["500 MB × 10 versões = 5000 MB.",
                    "÷ 1000.",
                    "Sai <code>5.0 GB</code>."],
         "x": "O Git guarda cada versão para sempre, e todo clone baixa tudo. O DVC guarda os dados num armazenamento à parte e deixa no Git só um arquivo pequeno com o hash."},
        {"k": "saida", "pergunta": "Promovendo um modelo no registro: a v3 vai para produção e a v2 é arquivada. O que aparece?",
         "codigo": c('''
            registro = {"v1": "arquivado", "v2": "produção", "v3": "homologação"}
            registro["v2"], registro["v3"] = "arquivado", "produção"
            print([v for v, e in registro.items() if e == "produção"], list(registro.values()).count("arquivado"))
         '''),
         "opcoes": ["['v3'] 2", "['v2'] 1", "['v2', 'v3'] 1", "[] 3"],
         "correta": 0,
         "porques": ["", "A v2 foi arquivada.", "A v2 saiu de produção.", "A v3 está em produção."],
         "passos": ["v2 vira arquivado; v3 vira produção.",
                    "Em produção: v3.",
                    "Arquivados: v1 e v2 = 2."],
         "x": "O registro diz qual versão está em produção, e voltar atrás é só promover a anterior. Nada de \"modelo_final_v2_agora_vai.pkl\" numa pasta."},
        {"k": "lacuna", "pergunta": "Complete para obter o hash em texto hexadecimal (64 caracteres, no SHA-256).",
         "codigo": c('''
            import hashlib
            print(len(hashlib.sha256(b"dados").____()))
         '''),
         "opcoes": ["hexdigest", "digest", "update", "copy"], "correta": 0, "saida": "64",
         "porques": ["", "<code>digest</code> dá 32 bytes, e não 64 caracteres.", "<code>update</code> precisa de dados: TypeError.", "<code>copy</code> devolve outro objeto de hash, sem tamanho: TypeError."],
         "passos": ["O SHA-256 tem 32 bytes.",
                    "Em hexadecimal, cada byte vira 2 caracteres.",
                    "Sai <code>64</code>."],
         "x": "hexdigest dá o hash como texto, fácil de guardar e comparar; digest dá os bytes crus (32)."},
        {"k": "lacuna", "pergunta": "No Git, o DVC guarda só um arquivo pequeno (.dvc) apontando para os dados. Complete para ler o caminho do arquivo de dados.",
         "codigo": c('''
            ponteiro = {"outs": [{"md5": "3f2a9c", "path": "dados/treino.csv"}]}
            print(ponteiro["outs"][0]["____"])
         '''),
         "opcoes": ["path", "md5", "outs", "size"], "correta": 0, "saida": "dados/treino.csv",
         "porques": ["", "md5 é o hash.", "\"outs\" está fora, um nível acima: KeyError.", "Não há \"size\": KeyError."],
         "passos": ["outs[0] tem md5 e path.",
                    "O caminho é \"path\".",
                    "Sai <code>dados/treino.csv</code>."],
         "x": "O .dvc tem o hash e o caminho; os dados de verdade ficam no armazenamento remoto. <code>dvc pull</code> baixa a versão que o hash indica."},
        {"k": "erro", "pergunta": "Conteúdos diferentes deveriam dar versões diferentes. Em qual linha está o erro?",
         "codigo": c('''
            import hashlib

            def versao(nome, conteudo):
                return hashlib.sha256(nome.encode()).hexdigest()[:8]

            print(versao("treino.csv", b"1,2") == versao("treino.csv", b"1,3"))
         '''),
         "linha": 4, "correcao": "    return hashlib.sha256(conteudo).hexdigest()[:8]", "saida": "False",
         "passos": ["Na linha 4, o hash vem do nome, que é igual nas duas.",
                    "A versão deve vir do conteúdo.",
                    "Conteúdos diferentes: <code>False</code>."],
         "x": "O nome do arquivo não muda quando os dados mudam. A versão precisa vir do conteúdo."},
        {"k": "erro", "pergunta": "Para refazer o modelo, a linhagem precisa de código, dados e parâmetros. Em qual linha está o erro?",
         "codigo": c('''
            linhagem = {"codigo": "commit a1b2c3", "params": {"max_depth": 6}}
            obrigatorios = {"codigo", "dados", "params"}
            print(sorted(obrigatorios - set(linhagem)) == [])
         '''),
         "linha": 1, "correcao": 'linhagem = {"codigo": "commit a1b2c3", "dados": "sha256 9f8e7d", "params": {"max_depth": 6}}', "saida": "True",
         "passos": ["Na linha 1, falta a versão dos dados.",
                    "Acrescente \"dados\".",
                    "Nada falta: <code>True</code>."],
         "x": "Sem a versão dos dados, o mesmo código e os mesmos parâmetros podem gerar outro modelo, e ninguém sabe por quê."},
        {"k": "conceito", "pergunta": "Um modelo em produção começou a errar. Com dados e modelos versionados, o que fica fácil?",
         "opcoes": ["Comparar com a versão anterior e voltar para ela, sabendo exatamente o que mudou", "Nada muda", "Treinar sem dados", "Apagar o histórico"],
         "correta": 0,
         "porques": ["", "Muda: você sabe o que mudou.", "Não dá para treinar sem dados.", "Apagar o histórico é o oposto."],
         "passos": ["Cada versão tem código, dados e parâmetros registrados.",
                    "Dá para comparar e voltar para a anterior."],
         "x": "Sem versões, a pergunta \"o que mudou?\" vira arqueologia."},
        {"k": "conceito", "pergunta": "Para que serve um registro de modelos (model registry)?",
         "opcoes": ["Guardar as versões dos modelos com metadados e marcar qual está em produção", "Treinar modelos mais rápido", "Rotular dados", "Monitorar a GPU"],
         "correta": 0,
         "porques": ["", "Não treina.", "Não rotula.", "Não monitora GPU."],
         "passos": ["O registro guarda as versões dos modelos.",
                    "E marca qual está em produção."],
         "x": "O registro liga cada versão à sua linhagem (código, dados, métricas) e controla as promoções."},
    ],

    # ------------------------------------------------------------------ MLflow
    "MLflow ou Weights & Biases": [
        {"k": "saida", "pergunta": "Um rastreador de experimentos de brinquedo, como o MLflow: cada execução guarda parâmetros e métricas. Qual foi a melhor?",
         "codigo": c('''
            execucoes = []

            def registrar(nome, params, metricas):
                execucoes.append({"nome": nome, "params": params, "metricas": metricas})

            for prof in [2, 4, 8]:
                r2 = {2: 0.31, 4: 0.42, 8: 0.39}[prof]
                registrar(f"rf-prof-{prof}", {"max_depth": prof}, {"r2": r2})

            melhor = max(execucoes, key=lambda e: e["metricas"]["r2"])
            print(len(execucoes), melhor["nome"], melhor["params"])
         '''),
         "opcoes": ["3 rf-prof-4 {'max_depth': 4}", "3 rf-prof-8 {'max_depth': 8}", "1 rf-prof-4 {'max_depth': 4}", "3 rf-prof-2 {'max_depth': 2}"],
         "correta": 0,
         "porques": ["", "O 8 tem r² 0.39, menor que 0.42.", "São 3 execuções.", "O 2 tem o menor r²."],
         "passos": ["Três execuções registradas.",
                    "O maior r² é 0.42, da profundidade 4.",
                    "Sai <code>3 rf-prof-4 {'max_depth': 4}</code>."],
         "x": "Com tudo registrado, escolher o melhor é uma consulta, e não um esforço de memória. O MLflow faz isso com <code>log_param</code>, <code>log_metric</code> e uma tela para comparar."},
        {"k": "saida", "pergunta": "Comparando três execuções pela acurácia. Que taxas de aprendizado aparecem, da melhor execução para a pior?",
         "codigo": c('''
            execucoes = {"a": {"lr": 0.1, "acc": 0.81}, "b": {"lr": 0.01, "acc": 0.86}, "c": {"lr": 0.001, "acc": 0.84}}
            ordem = sorted(execucoes, key=lambda k: execucoes[k]["acc"], reverse=True)
            print([(k, execucoes[k]["lr"]) for k in ordem])
         '''),
         "opcoes": ["[('b', 0.01), ('c', 0.001), ('a', 0.1)]", "[('a', 0.1), ('b', 0.01), ('c', 0.001)]", "[('b', 0.01), ('a', 0.1), ('c', 0.001)]", "[('c', 0.001), ('b', 0.01), ('a', 0.1)]"],
         "correta": 0,
         "porques": ["", "Essa é a ordem do dicionário, e não da acurácia.", "c (0.84) vem antes de a (0.81).", "b (0.86) é a melhor."],
         "passos": ["Acurácias: b 0.86, c 0.84, a 0.81.",
                    "Da melhor para a pior: b, c, a.",
                    "Com as taxas: 0.01, 0.001 e 0.1."],
         "x": "Comparar execuções lado a lado mostra tendências: aqui, a taxa intermediária foi melhor que as extremas."},
        {"k": "saida", "pergunta": "Também vale registrar o que não deu certo. Quais experimentos ficaram abaixo de 0,8?",
         "codigo": c('''
            experimentos = [("sem normalizar", 0.62), ("normalizado", 0.81), ("normalizado + atributos novos", 0.79)]
            ruins = [nome for nome, acc in experimentos if acc < 0.8]
            print(ruins)
         '''),
         "opcoes": ["['sem normalizar', 'normalizado + atributos novos']", "['sem normalizar']", "['normalizado']", "[]"],
         "correta": 0,
         "porques": ["", "0.79 também fica abaixo de 0.8.", "0.81 passa.", "Dois ficam abaixo."],
         "passos": ["0.62 &lt; 0.8 e 0.79 &lt; 0.8.",
                    "0.81 não.",
                    "Sai a lista com os dois."],
         "x": "Os experimentos ruins evitam que alguém (você, daqui a um mês) repita o mesmo teste. Eles também contam a história de como você chegou ao modelo final."},
        {"k": "saida", "pergunta": "Artefatos (o modelo, gráficos) ficam guardados junto da execução que os gerou. O que aparece?",
         "codigo": c('''
            run_id = "a1b2c3"
            artefatos = {"modelo": f"mlruns/0/{run_id}/artifacts/modelo", "grafico": f"mlruns/0/{run_id}/artifacts/curva.png"}
            print(all(run_id in caminho for caminho in artefatos.values()), len(artefatos))
         '''),
         "opcoes": ["True 2", "False 2", "True 1", "False 0"],
         "correta": 0,
         "porques": ["", "Os dois caminhos têm o run_id.", "São 2 artefatos.", "São 2 artefatos, e os dois têm o run_id."],
         "passos": ["Os dois caminhos contêm \"a1b2c3\".",
                    "O dicionário tem 2 itens.",
                    "Sai <code>True 2</code>."],
         "x": "Cada artefato fica ligado ao seu run_id: o gráfico da curva de aprendizado e o modelo daquela execução, junto com os parâmetros e as métricas."},
        {"k": "lacuna", "pergunta": "Complete para escolher a execução com o maior R².",
         "codigo": c('''
            execucoes = [{"nome": "a", "r2": 0.3}, {"nome": "b", "r2": 0.5}]
            melhor = ____(execucoes, key=lambda e: e["r2"])
            print(melhor["nome"])
         '''),
         "opcoes": ["max", "min", "sorted", "sum"], "correta": 0, "saida": "b",
         "porques": ["", "<code>min</code> pega o pior R².", "<code>sorted</code> devolve uma lista: lista[\"nome\"] dá TypeError.", "<code>sum</code> não soma dicionários: TypeError."],
         "passos": ["R²: a 0.3, b 0.5.",
                    "O maior é b.",
                    "Sai <code>b</code>."],
         "x": "Para métricas de erro (como o RMSE), o melhor é o menor: aí se usa min."},
        {"k": "lacuna", "pergunta": "Parâmetros (o que você escolheu) e métricas (o que você mediu) ficam separados. Complete.",
         "codigo": c('''
            run = {"params": {}, "metrics": {}}
            run["____"]["max_depth"] = 4
            run["metrics"]["r2"] = 0.42
            print(run)
         '''),
         "opcoes": ["params", "metrics", "run", "max_depth"], "correta": 0, "saida": "{'params': {'max_depth': 4}, 'metrics': {'r2': 0.42}}",
         "porques": ["", "max_depth é escolha sua: é parâmetro.", "Não há chave \"run\": KeyError.", "Não há chave \"max_depth\" no topo: KeyError."],
         "passos": ["max_depth é escolhido por você: parâmetro.",
                    "r2 é medido: métrica.",
                    "Sai <code>{'params': {'max_depth': 4}, 'metrics': {'r2': 0.42}}</code>."],
         "x": "<code>mlflow.log_param(\"max_depth\", 4)</code> e <code>mlflow.log_metric(\"r2\", 0.42)</code>: separar os dois permite filtrar e comparar."},
        {"k": "erro", "pergunta": "As três execuções deveriam ficar registradas, cada uma com o seu nome. Em qual linha está o erro?",
         "codigo": c('''
            execucoes = {}
            for prof, r2 in [(2, 0.31), (4, 0.42), (8, 0.39)]:
                execucoes["rf"] = {"max_depth": prof, "r2": r2}
            print(len(execucoes))
         '''),
         "linha": 3, "correcao": '    execucoes[f"rf-prof-{prof}"] = {"max_depth": prof, "r2": r2}', "saida": "3",
         "passos": ["Na linha 3, a chave é sempre \"rf\": cada execução apaga a anterior.",
                    "Use um nome único por execução.",
                    "Sai <code>3</code>."],
         "x": "Com o mesmo nome, cada execução apagou a anterior, e só sobrou a última. Dê a cada execução um nome (ou id) único."},
        {"k": "erro", "pergunta": "A métrica registrada para comparar modelos deveria ser a de validação. Em qual linha está o erro?",
         "codigo": c('''
            r2_treino, r2_validacao = 0.98, 0.41
            registrado = {"r2": r2_treino}
            print(registrado["r2"] < 0.9)
         '''),
         "linha": 2, "correcao": 'registrado = {"r2": r2_validacao}', "saida": "True",
         "passos": ["Na linha 2, registra 0.98, do treino.",
                    "Registre a validação: 0.41.",
                    "0.41 &lt; 0.9: <code>True</code>."],
         "x": "Comparar pela métrica de treino premia o modelo que mais decorou. Registre as duas, mas escolha pela validação."},
        {"k": "conceito", "pergunta": "O que o MLflow registra?",
         "opcoes": ["Parâmetros, métricas, artefatos (como o modelo) e a versão do código de cada execução", "Só o código", "Só os dados", "As mensagens da equipe"],
         "correta": 0,
         "porques": ["", "Registra mais que o código.", "Registra mais que os dados.", "Não registra conversas."],
         "passos": ["Cada execução guarda parâmetros, métricas e artefatos.",
                    "E a versão do código que a gerou."],
         "x": "Com isso, cada resultado tem endereço: dá para voltar a qualquer execução e refazê-la."},
        {"k": "conceito", "pergunta": "MLflow ou Weights &amp; Biases: qual escolher?",
         "opcoes": ["O MLflow é aberto e roda no seu servidor; o W&amp;B é um serviço visual e colaborativo. Os dois registram o essencial", "Só o MLflow funciona com PyTorch", "O W&amp;B não registra métricas", "Nenhum dos dois guarda modelos"],
         "correta": 0,
         "porques": ["", "Os dois funcionam com PyTorch.", "O W&amp;B registra métricas.", "Os dois guardam modelos."],
         "passos": ["MLflow: aberto, no seu servidor.",
                    "W&amp;B: serviço pronto, visual e colaborativo."],
         "x": "Escolha pelo contexto (dados sensíveis, equipe, orçamento). O hábito de registrar tudo importa mais que a ferramenta."},
    ],

    # ------------------------------------------------------------------ Monitoramento
    "Monitoramento de modelos": [
        {"k": "saida", "pergunta": "PSI (índice de estabilidade da população): compara a distribuição de um atributo no treino e na produção, faixa por faixa. O que aparece?",
         "codigo": c('''
            import math
            treino = [0.25, 0.25, 0.25, 0.25]       # fração em cada faixa
            producao = [0.10, 0.20, 0.30, 0.40]
            psi = sum((p - t) * math.log(p / t) for t, p in zip(treino, producao))
            print(round(psi, 3))
         '''),
         "opcoes": ["0.228", "0.0", "0.5", "1.0"],
         "correta": 0,
         "porques": ["", "As faixas mudaram: o PSI não é 0.", "A soma dá 0.228.", "A soma dá 0.228."],
         "passos": ["Faixa 1: (−0.15) × ln(0.4) ≈ 0.137. Faixa 2: (−0.05) × ln(0.8) ≈ 0.011.",
                    "Faixa 3: 0.05 × ln(1.2) ≈ 0.009. Faixa 4: 0.15 × ln(1.6) ≈ 0.071.",
                    "Soma ≈ <code>0.228</code>."],
         "x": "Regra prática: abaixo de 0,1, estável; entre 0,1 e 0,25, atenção; acima de 0,25, mudança forte. Aqui, 0,228: hora de investigar."},
        {"k": "saida", "pergunta": "Classificando mudanças: desvio de dados (as entradas mudaram) ou de conceito (a relação entre entrada e resposta mudou). O que aparece?",
         "codigo": c('''
            casos = {
                "a idade média dos clientes subiu de 30 para 45": "dados",
                "a mesma compra que era normal agora é fraude": "conceito",
                "chegou um produto novo que o modelo nunca viu": "dados",
            }
            print(sorted(set(casos.values())), list(casos.values()).count("dados"))
         '''),
         "opcoes": ["['conceito', 'dados'] 2", "['dados'] 3", "['conceito', 'dados'] 1", "['conceito'] 1"],
         "correta": 0,
         "porques": ["", "Há um caso de conceito.", "\"dados\" aparece 2 vezes.", "Há os dois tipos."],
         "passos": ["Idade e produto novo: dados.",
                    "A mesma compra virar fraude: conceito.",
                    "Sai <code>['conceito', 'dados'] 2</code>."],
         "x": "No desvio de dados, o mundo manda entradas diferentes; no de conceito, as mesmas entradas passam a ter outra resposta certa. Os dois pedem novo treino, mas se detectam de jeitos diferentes."},
        {"k": "saida", "pergunta": "Transformando o PSI em níveis de alerta. O que aparece?",
         "codigo": c('''
            def nivel(psi):
                if psi < 0.1:
                    return "estável"
                if psi < 0.25:
                    return "atenção"
                return "alerta"

            print([nivel(p) for p in [0.05, 0.18, 0.4]])
         '''),
         "opcoes": ["['estável', 'atenção', 'alerta']", "['estável', 'estável', 'alerta']", "['atenção', 'atenção', 'alerta']", "['estável', 'atenção', 'atenção']"],
         "correta": 0,
         "porques": ["", "0.18 passa de 0.1: atenção.", "0.05 fica abaixo de 0.1: estável.", "0.4 passa de 0.25: alerta."],
         "passos": ["0.05: estável.",
                    "0.18: atenção.",
                    "0.4: alerta."],
         "x": "Alertas com níveis evitam tanto o silêncio quanto o excesso de avisos (que ninguém lê depois de uma semana)."},
        {"k": "saida", "pergunta": "A acurácia continua boa, mas as vendas vindas das recomendações caíram. Qual a queda, e a acurácia ainda passa do mínimo de 0,9?",
         "codigo": c('''
            semanas = {"s1": (0.91, 120), "s2": (0.90, 118), "s3": (0.90, 84)}   # (acurácia, vendas recomendadas)
            queda = (semanas["s1"][1] - semanas["s3"][1]) / semanas["s1"][1]
            print(f"{queda:.0%}", semanas["s3"][0] >= 0.9)
         '''),
         "opcoes": ["30% True", "30% False", "3% True", "0% True"],
         "correta": 0,
         "porques": ["", "0.90 ≥ 0.9 é True.", "(120 − 84) / 120 = 30%.", "As vendas caíram."],
         "passos": ["Queda: (120 − 84) / 120 = 0.30.",
                    "Acurácia na s3: 0.90 ≥ 0.9.",
                    "Sai <code>30% True</code>."],
         "x": "Métricas técnicas podem ficar estáveis enquanto o negócio piora (mudou o público, mudou a vitrine). Vigie as duas."},
        {"k": "lacuna", "pergunta": "Complete o termo de uma faixa no PSI.",
         "codigo": c('''
            import math
            t, p = 0.25, 0.40
            print(round((p - t) * math.____(p / t), 4))
         '''),
         "opcoes": ["log", "exp", "sqrt", "log10"], "correta": 0, "saida": "0.0705",
         "porques": ["", "<code>exp</code> não é a fórmula.", "<code>sqrt</code> não é a fórmula.", "O PSI usa o log natural."],
         "passos": ["p − t = 0.15.",
                    "ln(0.40 / 0.25) = ln 1.6 ≈ 0.47.",
                    "0.15 × 0.47 ≈ <code>0.0705</code>."],
         "x": "Cada faixa soma (produção − treino) × ln(produção ÷ treino). Faixas que mudam muito pesam mais."},
        {"k": "lacuna", "pergunta": "Um alerta simples: a média de um atributo mudou mais de 20% em relação ao treino? Complete.",
         "codigo": c('''
            media_treino, media_producao = 30.0, 45.0
            mudanca = abs(media_producao - media_treino) / media_treino
            print(mudanca ____ 0.2)
         '''),
         "opcoes": [">", "<", "==", "<="], "correta": 0, "saida": "True",
         "porques": ["", "0.5 &lt; 0.2 é False.", "0.5 == 0.2 é False.", "0.5 &lt;= 0.2 é False."],
         "passos": ["Mudança: |45 − 30| / 30 = 0.5.",
                    "0.5 &gt; 0.2.",
                    "Sai <code>True</code>."],
         "x": "Médias e faixas por atributo são o começo; o PSI olha a distribuição inteira."},
        {"k": "erro", "pergunta": "Uma faixa ficou vazia na produção, e a conta quebra. Em qual linha está o erro?",
         "codigo": c('''
            import math
            treino = [0.5, 0.5]
            producao = [0.0, 1.0]
            psi = sum((p - t) * math.log(p / t) for t, p in zip(treino, producao))
            print(psi > 0.25)
         '''),
         "linha": 3, "correcao": "producao = [max(p, 1e-4) for p in [0.0, 1.0]]", "saida": "True",
         "passos": ["Na linha 3, a faixa 0.0 leva a ln(0): ValueError.",
                    "Troque o zero por um valor pequeno.",
                    "O PSI fica alto: <code>True</code>."],
         "x": "ln(0) não existe. Na prática, troca-se a fração zero por um valor bem pequeno antes de calcular."},
        {"k": "erro", "pergunta": "O desvio deveria ser medido contra a distribuição do treino. Em qual linha está o erro?",
         "codigo": c('''
            treino = [0.25, 0.25, 0.25, 0.25]
            semana_passada = [0.10, 0.20, 0.30, 0.40]
            esta_semana = [0.10, 0.20, 0.30, 0.40]
            referencia = semana_passada
            mudou = any(abs(a - b) > 0.05 for a, b in zip(referencia, esta_semana))
            print(mudou)
         '''),
         "linha": 4, "correcao": "referencia = treino", "saida": "True",
         "passos": ["Na linha 4, compara com a semana passada, que é igual: False.",
                    "A referência é o treino.",
                    "Com o treino, a mudança aparece: <code>True</code>."],
         "x": "Comparando só uma semana com a outra, uma mudança lenta e constante nunca aparece. A referência é o que o modelo viu no treino."},
        {"k": "conceito", "pergunta": "O que é data drift?",
         "opcoes": ["A distribuição das entradas em produção ficou diferente da do treino", "O modelo foi apagado", "Os dados foram criptografados", "A GPU esquentou"],
         "correta": 0,
         "porques": ["", "Nada foi apagado.", "Não tem relação com criptografia.", "Não tem relação com a GPU."],
         "passos": ["O modelo aprendeu com uma distribuição.",
                    "Se as entradas mudam, ele passa a ver dados diferentes."],
         "x": "Modelos envelhecem: o mundo muda, e o que o modelo aprendeu deixa de valer aos poucos."},
        {"k": "conceito", "pergunta": "A resposta certa às vezes só chega semanas depois (por exemplo, se o cliente pagou o empréstimo). O que monitorar enquanto isso?",
         "opcoes": ["As entradas e as saídas do modelo (distribuições, PSI), que estão disponíveis na hora", "Nada, só esperar", "Só o uso de CPU", "O número de linhas do código"],
         "correta": 0,
         "porques": ["", "Esperar deixa o problema crescer sem aviso.", "CPU não mostra mudança nos dados.", "Linhas de código não medem o modelo."],
         "passos": ["Sem a resposta certa, não dá para medir a acurácia.",
                    "As entradas e as previsões já estão disponíveis."],
         "x": "Entradas e previsões mudando de distribuição são o primeiro aviso, antes de a acurácia real poder ser medida."},
    ],

    # ------------------------------------------------------------------ Portfólio
    "3 a 5 projetos documentados no GitHub": [
        {"k": "saida", "pergunta": "Conferindo se 3 projetos cobrem as habilidades que você quer mostrar. O que aparece?",
         "codigo": c('''
            projetos = {
                "previsão de demanda": {"dados", "ML"},
                "classificador de imagens": {"DL"},
                "assistente com RAG": {"LLM", "engenharia"},
            }
            todas = {"dados", "ML", "DL", "LLM", "engenharia"}
            cobertas = set().union(*projetos.values())
            print(len(projetos), sorted(todas - cobertas))
         '''),
         "opcoes": ["3 []", "3 ['LLM']", "5 []", "3 ['dados', 'ML']"],
         "correta": 0,
         "porques": ["", "LLM está no assistente com RAG.", "São 3 projetos.", "dados e ML estão na previsão de demanda."],
         "passos": ["União: dados, ML, DL, LLM e engenharia.",
                    "Nada falta.",
                    "Sai <code>3 []</code>."],
         "x": "Poucos projetos, cada um mostrando algo diferente: dados, ML clássico, deep learning, LLMs e engenharia (API, deploy, testes)."},
        {"k": "saida", "pergunta": "Antes de publicar, uma checagem dos arquivos que nunca deveriam ir para o repositório. O que aparece?",
         "codigo": c('''
            arquivos = ["README.md", "src/app.py", ".env", "notebooks/eda.ipynb", "credenciais.json"]
            suspeitos = [a for a in arquivos if a.endswith((".env", "credenciais.json"))]
            print(suspeitos)
         '''),
         "opcoes": ["['.env', 'credenciais.json']", "[]", "['.env']", "['src/app.py']"],
         "correta": 0,
         "porques": ["", "Os dois casam.", "credenciais.json também casa.", "app.py não casa."],
         "passos": ["\".env\" termina em \".env\".",
                    "\"credenciais.json\" casa com o segundo.",
                    "Sai <code>['.env', 'credenciais.json']</code>."],
         "x": "Chaves e senhas não vão para o Git, nem em commits antigos: o histórico guarda tudo. Use .gitignore e variáveis de ambiente desde o primeiro commit."},
        {"k": "lacuna", "pergunta": "Complete: o arquivo de segredos precisa estar no .gitignore.",
         "codigo": c('''
            gitignore = [".env", "__pycache__/", "dados/brutos/"]
            print("____" in gitignore)
         '''),
         "opcoes": [".env", "README.md", "src/", "requirements.txt"], "correta": 0, "saida": "True",
         "porques": ["", "README.md deve ir para o Git.", "O código deve ir para o Git.", "requirements.txt deve ir para o Git."],
         "passos": ["O arquivo de segredos é o .env.",
                    "Ele está no .gitignore.",
                    "Sai <code>True</code>."],
         "x": "O .gitignore impede que o arquivo entre por engano num <code>git add .</code>."},
        {"k": "conceito", "pergunta": "Quantos projetos são recomendados no portfólio?",
         "opcoes": ["De 3 a 5, completos e bem documentados", "Um só, gigante", "Trinta projetos de tutorial", "Nenhum: basta o currículo"],
         "correta": 0,
         "porques": ["", "Um gigante é difícil de avaliar.", "Muitos tutoriais não mostram autonomia.", "O portfólio mostra o que o currículo só diz."],
         "passos": ["Recrutadores olham poucos repositórios.",
                    "Poucos, completos e bem documentados."],
         "x": "Recrutadores olham poucos repositórios, por poucos minutos. Qualidade e clareza ganham da quantidade."},
        {"k": "conceito", "pergunta": "O que diferencia um projeto de portfólio de um projeto \"de tutorial\"?",
         "opcoes": ["Um problema real escolhido por você, com dados pouco usados, decisões explicadas e resultado medido", "Usar o dataset do Titanic", "Ter muitas linhas de código", "Usar a biblioteca mais nova"],
         "correta": 0,
         "porques": ["", "Titanic é o exemplo clássico de tutorial.", "Muitas linhas não mostram nada.", "Biblioteca nova não é diferencial."],
         "passos": ["Projeto próprio mostra que você escolheu e resolveu um problema.",
                    "Decisões explicadas e resultado medido."],
         "x": "Tutorial mostra que você segue instruções; projeto próprio mostra que você resolve problemas."},
        {"k": "conceito", "pergunta": "Um recrutador tem 2 minutos para olhar o seu repositório. O que ele deve achar logo?",
         "opcoes": ["Um README com o problema, o resultado em uma linha, uma imagem ou demo e como rodar", "Uma pasta com 40 notebooks sem nome", "O código, sem explicação", "Só a licença"],
         "correta": 0,
         "porques": ["", "Pasta confusa espanta.", "Código sem explicação não é lido em 2 minutos.", "A licença não diz o que o projeto faz."],
         "passos": ["Em 2 minutos, só o topo do README é lido.",
                    "Ali precisam estar o problema, o resultado e como rodar."],
         "x": "O topo do README é a vitrine: se ali não estiver claro, o resto nem é lido."},
        {"k": "conceito", "pergunta": "Você subiu sem querer uma chave de API num commit. O que fazer?",
         "opcoes": ["Revogar (trocar) a chave na hora; apagar o arquivo não basta, porque o histórico guarda", "Apagar o arquivo e seguir", "Deixar, porque ninguém vai ver", "Tornar o repositório privado e esquecer"],
         "correta": 0,
         "porques": ["", "O histórico guarda a chave.", "Robôs acham chaves em minutos.", "A chave já pode ter sido copiada."],
         "passos": ["Uma chave publicada deve ser tratada como vazada.",
                    "Revogue e gere outra."],
         "x": "Robôs varrem o GitHub atrás de chaves o tempo todo. Considere vazada qualquer chave que foi publicada, mesmo por um minuto."},
        {"k": "conceito", "pergunta": "Qual estrutura deixa o projeto fácil de entender?",
         "codigo": c('''
            projeto/
            ├── README.md
            ├── requirements.txt
            ├── src/          # código reutilizável
            ├── notebooks/    # exploração
            ├── tests/
            └── app/          # API ou demo
         '''),
         "opcoes": ["Pastas separando código, exploração, testes e demo, com README e dependências na raiz", "Tudo num notebook só", "Arquivos soltos na raiz", "Uma pasta por dia de trabalho"],
         "correta": 0,
         "porques": ["", "Um notebook só mistura tudo.", "Arquivos soltos confundem.", "Pasta por dia não diz o que tem."],
         "passos": ["Cada pasta tem um papel claro.",
                    "Quem abre acha código, testes e demo no lugar esperado."],
         "x": "Uma estrutura previsível mostra organização, e quem abre acha cada coisa no lugar esperado."},
        {"k": "conceito", "pergunta": "Vale incluir um projeto inacabado?",
         "opcoes": ["Só se estiver claro o que foi feito, o que falta e o que você aprendeu; melhor ainda, termine uma versão menor", "Sim, quanto mais repositórios melhor", "Nunca mostre nada", "Só se for privado"],
         "correta": 0,
         "porques": ["", "Quantidade não compensa.", "Mostrar é o objetivo do portfólio.", "Privado ninguém vê."],
         "passos": ["Inacabado sem explicação parece abandonado.",
                    "Uma versão menor e completa é melhor."],
         "x": "Uma versão pequena e completa vale mais que uma grande pela metade."},
        {"k": "conceito", "pergunta": "Qual destes projetos mostra mais engenharia?",
         "opcoes": ["Um modelo servido por uma API com testes, Docker e deploy, com link para testar", "Um notebook com 99% de acurácia no Titanic", "Uma lista de cursos concluídos", "Um print do treinamento"],
         "correta": 0,
         "porques": ["", "Titanic com 99% sugere vazamento e não mostra engenharia.", "Lista de cursos não é projeto.", "Print do treino não mostra o modelo em uso."],
         "passos": ["Engenharia é levar o modelo até alguém usar.",
                    "API, testes, Docker e deploy mostram isso."],
         "x": "Levar um modelo até as pessoas usarem é o que muitas vagas pedem, e o que poucos portfólios mostram."},
    ],

    # ------------------------------------------------------------------ README
    "READMEs com problema, solução e resultados": [
        {"k": "saida", "pergunta": "Conferindo a estrutura de um README: as seções e a linha logo abaixo do título. O que aparece?",
         "codigo": c('''
            readme = """# Previsão de demanda
            Erro 23% menor que a planilha atual.
            ## Problema
            ## Solução
            ## Resultados
            ## Como rodar
            """
            secoes = [l[3:] for l in readme.splitlines() if l.startswith("## ")]
            print(secoes, readme.splitlines()[1])
         '''),
         "opcoes": ["['Problema', 'Solução', 'Resultados', 'Como rodar'] Erro 23% menor que a planilha atual.", "['Problema', 'Solução', 'Resultados', 'Como rodar'] ## Problema", "['Previsão de demanda'] Erro 23% menor que a planilha atual.", "[] Erro 23% menor que a planilha atual."],
         "correta": 0,
         "porques": ["", "A linha 1 (a segunda) é o resultado, e não a primeira seção.", "O título usa \"# \", e não \"## \".", "Há 4 linhas com \"## \"."],
         "passos": ["Linhas com \"## \": Problema, Solução, Resultados e Como rodar.",
                    "<code>l[3:]</code> tira o \"## \".",
                    "A linha 1 é o resultado: \"Erro 23% menor…\"."],
         "x": "Logo abaixo do título, o resultado em uma linha; depois, problema, solução, resultados e como rodar. Quem para de ler no meio ainda leva o principal."},
        {"k": "saida", "pergunta": "Escrevendo o resultado com números: a melhora absoluta e a relativa. O que aparece?",
         "codigo": c('''
            erro_antes, erro_depois = 18.0, 13.9
            print(f"erro caiu {erro_antes - erro_depois:.1f} pontos ({(erro_antes - erro_depois) / erro_antes:.0%})")
         '''),
         "opcoes": ["erro caiu 4.1 pontos (23%)", "erro caiu 4.1 pontos (4%)", "erro caiu 13.9 pontos (77%)", "erro caiu 23 pontos (4.1%)"],
         "correta": 0,
         "porques": ["", "A porcentagem divide por 18: 4.1 / 18 ≈ 23%.", "13.9 é o erro depois, e não a queda.", "Está invertido."],
         "passos": ["Queda: 18.0 − 13.9 = 4.1 pontos.",
                    "Relativa: 4.1 / 18 ≈ 0.23.",
                    "Sai <code>erro caiu 4.1 pontos (23%)</code>."],
         "x": "\"Melhorou bastante\" não convence; \"erro 23% menor que a planilha atual\" convence. Compare com uma linha de base que o leitor entenda."},
        {"k": "lacuna", "pergunta": "A seção \"Como rodar\" termina com o comando que executa o projeto. Complete.",
         "codigo": c('''
            passos = ["git clone https://github.com/voce/projeto", "cd projeto", "pip install -r requirements.txt", "____"]
            print(passos[-1].startswith("python"))
         '''),
         "opcoes": ["python app.py", "pip freeze", "git push", "cd .."], "correta": 0, "saida": "True",
         "porques": ["", "<code>pip freeze</code> não roda o projeto.", "<code>git push</code> envia código.", "<code>cd ..</code> sai da pasta."],
         "passos": ["O último passo roda o projeto.",
                    "\"python app.py\" começa com \"python\".",
                    "Sai <code>True</code>."],
         "x": "Teste as instruções numa pasta limpa: se você precisou de um passo que não está escrito, o leitor também vai precisar."},
        {"k": "conceito", "pergunta": "O que vem primeiro num README?",
         "opcoes": ["O que o projeto faz e o resultado principal, em uma linha, com uma imagem ou demo", "A licença", "A lista de bibliotecas", "O histórico de versões"],
         "correta": 0,
         "porques": ["", "A licença vai no fim.", "A lista de bibliotecas fica no requirements.", "O histórico não interessa a quem chega."],
         "passos": ["Quem abre quer saber o que o projeto faz.",
                    "O topo diz isso, com o resultado principal."],
         "x": "O topo responde \"por que eu leria isto?\". Os detalhes vêm depois."},
        {"k": "conceito", "pergunta": "Por que mostrar as limitações do projeto?",
         "opcoes": ["Mostra maturidade e honestidade: você entende onde o modelo falha e o que faria a seguir", "Para diminuir a nota do projeto", "Porque o GitHub exige", "Não se deve mostrar"],
         "correta": 0,
         "porques": ["", "Não diminui: mostra que você conhece o modelo.", "O GitHub não exige.", "Mostrar é sinal de maturidade."],
         "passos": ["Todo modelo falha em algum caso.",
                    "Mostrar onde ele falha mostra que você entende o que fez."],
         "x": "Quem contrata sabe que todo modelo falha em algum lugar; quer ver se você sabe onde."},
        {"k": "conceito", "pergunta": "Os resultados devem ter:",
         "opcoes": ["Números comparados com uma linha de base, e como foram medidos", "Só adjetivos", "Só o código", "A acurácia no treino"],
         "correta": 0,
         "porques": ["", "Adjetivos não medem nada.", "Código não é resultado.", "A métrica de treino engana."],
         "passos": ["Um número sozinho não diz se é bom.",
                    "Comparado com a linha de base, diz."],
         "x": "Número sem comparação não diz nada: 80% de acerto é bom ou ruim? Depende da linha de base."},
        {"k": "conceito", "pergunta": "Uma pessoa sem conhecimento técnico vai ler o topo do README. Qual frase funciona melhor?",
         "opcoes": ["\"Prevê a demanda da semana com erro 23% menor que a planilha atual\"", "\"Usa XGBoost com 400 árvores e learning rate 0,05\"", "\"Projeto de ML\"", "\"Ver o notebook\""],
         "correta": 0,
         "porques": ["", "Detalhes técnicos não dizem o valor.", "\"Projeto de ML\" não diz nada.", "Mandar ler o notebook afasta o leitor."],
         "passos": ["Quem não é técnico quer saber o resultado.",
                    "A frase certa diz o que faz e quanto melhora."],
         "x": "Comece pelo valor para quem usa; os detalhes técnicos ficam na seção de solução."},
        {"k": "conceito", "pergunta": "O que incluir em \"Como rodar\"?",
         "opcoes": ["Os comandos exatos, na ordem, testados numa máquina limpa", "Só \"instale as dependências\"", "Um link para a documentação do Python", "Nada: o código se explica"],
         "correta": 0,
         "porques": ["", "\"Instale as dependências\" não diz como.", "A documentação do Python não roda o projeto.", "O código não diz os comandos."],
         "passos": ["Quem chega precisa dos comandos exatos.",
                    "Testados numa máquina limpa, eles funcionam."],
         "x": "Um projeto que ninguém consegue rodar parece não funcionar."},
        {"k": "conceito", "pergunta": "Qual imagem vale mais no README?",
         "opcoes": ["Um gráfico do resultado ou um GIF da demo funcionando", "O logo do Python", "Um print do terminal com o pip install", "Uma foto do computador"],
         "correta": 0,
         "porques": ["", "O logo não mostra o projeto.", "O pip install não mostra resultado.", "A foto do computador não diz nada."],
         "passos": ["Uma imagem do resultado é entendida em segundos.",
                    "Gráfico ou GIF da demo mostram que funciona."],
         "x": "Uma imagem do resultado é entendida em segundos, antes de qualquer texto."},
        {"k": "conceito", "pergunta": "Onde explicar as decisões (por que esse modelo, por que essa métrica)?",
         "opcoes": ["Na seção de solução, em poucas linhas, com o motivo de cada escolha", "Em lugar nenhum", "Só em comentários no código", "Num arquivo separado que ninguém abre"],
         "correta": 0,
         "porques": ["", "Sem explicação, as escolhas parecem aleatórias.", "Comentários ficam espalhados.", "Arquivo separado ninguém abre."],
         "passos": ["As decisões mostram o raciocínio.",
                    "A seção de solução é o lugar natural."],
         "x": "As decisões mostram o seu raciocínio, que é o que uma entrevista técnica vai querer explorar."},
    ],

    # ------------------------------------------------------------------ LinkedIn e Kaggle
    "Perfil ativo no LinkedIn e Kaggle": [
        {"k": "saida", "pergunta": "Conferindo quais palavras-chave de uma vaga aparecem no título do seu perfil. O que aparece?",
         "codigo": c('''
            vaga = {"python", "sql", "machine learning", "llm", "aws"}
            titulo = "Cientista de Dados | Python, SQL e Machine Learning".lower()
            print(sorted(p for p in vaga if p in titulo))
         '''),
         "opcoes": ["['machine learning', 'python', 'sql']", "['aws', 'llm']", "[]", "['python']"],
         "correta": 0,
         "porques": ["", "aws e llm não estão no título.", "Três palavras aparecem.", "sql e machine learning também aparecem."],
         "passos": ["Título em minúsculas: \"cientista de dados | python, sql e machine learning\".",
                    "Aparecem python, sql e machine learning.",
                    "Ordenadas: <code>['machine learning', 'python', 'sql']</code>."],
         "x": "Recrutadores buscam por cargo e palavras-chave. O título é o campo que mais pesa: o cargo desejado e 3 ou 4 tecnologias centrais."},
        {"k": "saida", "pergunta": "Mostrando a evolução no Kaggle: a sua posição numa competição, em percentual. O que aparece?",
         "codigo": c('''
            posicao, participantes = 312, 2600
            print(f"top {posicao / participantes:.0%}")
         '''),
         "opcoes": ["top 12%", "top 88%", "top 312%", "top 1%"],
         "correta": 0,
         "porques": ["", "88% seria contar de baixo para cima.", "Faltou dividir.", "312 / 2600 ≈ 12%."],
         "passos": ["312 / 2600 = 0.12.",
                    "Em porcentagem: 12%.",
                    "Sai <code>top 12%</code>."],
         "x": "\"Top 12% entre 2.600\" diz mais que \"participei\". E um notebook bem explicado conta tanto quanto a posição."},
        {"k": "lacuna", "pergunta": "Uma rotina leve: um post por semana e um notebook por mês. Quanto isso dá em seis meses? Complete.",
         "codigo": c('''
            meses, notebooks_por_mes = 6, 1
            posts = meses * 4
            print(posts, "posts e", meses ____ notebooks_por_mes, "notebooks em meio ano")
         '''),
         "opcoes": ["*", "+", "-", "/"], "correta": 0, "saida": "24 posts e 6 notebooks em meio ano",
         "porques": ["", "Somar dá 7.", "Subtrair dá 5.", "Dividir dá 6.0, um float."],
         "passos": ["Posts: 6 × 4 = 24.",
                    "Notebooks: 6 × 1 = 6.",
                    "Sai <code>24 posts e 6 notebooks em meio ano</code>."],
         "x": "Constância ganha de intensidade: 24 posts e 6 notebooks em meio ano formam um histórico que um recrutador vê."},
        {"k": "conceito", "pergunta": "Qual o campo mais importante para ser encontrado no LinkedIn?",
         "opcoes": ["O título (headline), com o cargo e as palavras-chave", "A foto de capa", "A lista de interesses", "O número de conexões"],
         "correta": 0,
         "porques": ["", "A capa não entra na busca.", "Interesses pesam pouco.", "Conexões não dizem o que você faz."],
         "passos": ["A busca do recrutador olha cargo e palavras-chave.",
                    "O título é o campo que mais aparece."],
         "x": "É ele que aparece nas buscas, nos comentários e nos convites."},
        {"k": "conceito", "pergunta": "O que escrever na seção \"Sobre\"?",
         "opcoes": ["Quem você é, o que resolve e 2 ou 3 resultados com números, com links para os projetos", "A sua história desde a infância", "Uma lista de 50 tecnologias", "Nada"],
         "correta": 0,
         "porques": ["", "A infância não interessa ao recrutador.", "Uma lista longa não diz o que você faz.", "Vazio desperdiça o espaço."],
         "passos": ["Diga o que você resolve.",
                    "Dê 2 ou 3 resultados com números e links."],
         "x": "Curto e concreto: quem lê deve sair sabendo o que você faz e onde ver."},
        {"k": "conceito", "pergunta": "Para que serve o Kaggle no portfólio?",
         "opcoes": ["Praticar com dados reais, aprender com os notebooks de outras pessoas e mostrar evolução", "Substituir os projetos do GitHub", "Conseguir emprego só pela posição", "Hospedar APIs"],
         "correta": 0,
         "porques": ["", "Não substitui projetos próprios.", "Posição sozinha não garante emprego.", "O Kaggle não hospeda APIs."],
         "passos": ["O Kaggle tem dados reais e notebooks de outras pessoas.",
                    "Serve para praticar e mostrar evolução."],
         "x": "O Kaggle complementa os projetos próprios; não os substitui."},
        {"k": "conceito", "pergunta": "Qual post tende a gerar mais conversa útil?",
         "opcoes": ["Um problema real que você resolveu, com o que deu errado e o que aprendeu", "\"Bom dia, rede!\"", "Uma lista de cursos concluídos", "Um print de certificado sem contexto"],
         "correta": 0,
         "porques": ["", "\"Bom dia\" não diz nada.", "Lista de cursos não mostra o que você faz.", "Certificado sem contexto não gera conversa."],
         "passos": ["Um problema real interessa a quem tem o mesmo problema.",
                    "O que deu errado e o que você aprendeu gera conversa."],
         "x": "Histórias concretas com números atraem quem trabalha com o mesmo problema, que é quem pode te indicar."},
        {"k": "conceito", "pergunta": "Qual rotina é mais eficaz?",
         "opcoes": ["Pouco e sempre: um post por semana e um notebook por mês", "Postar 10 vezes num dia e sumir", "Esperar ter um projeto perfeito", "Só curtir os posts dos outros"],
         "correta": 0,
         "porques": ["", "Maratonas acabam rápido.", "O perfeito nunca fica pronto.", "Só curtir não mostra o seu trabalho."],
         "passos": ["O que conta é aparecer sempre.",
                    "Uma rotina pequena se mantém por meses."],
         "x": "Uma rotina pequena se mantém por meses; uma maratona acaba em uma semana."},
        {"k": "conceito", "pergunta": "Ao mandar um convite de conexão para alguém da área, o que funciona melhor?",
         "opcoes": ["Uma mensagem curta e específica: por que quer conectar e algo concreto de que gostou no trabalho da pessoa", "Um convite sem mensagem pedindo emprego", "Um texto longo com o currículo", "O mesmo texto para 500 pessoas"],
         "correta": 0,
         "porques": ["", "Pedir emprego sem contexto afasta.", "Texto longo ninguém lê.", "O mesmo texto para todos parece spam."],
         "passos": ["Diga por que quer conectar.",
                    "Cite algo concreto do trabalho da pessoa."],
         "x": "Mensagem genérica parece spam; uma frase específica mostra que você leu o trabalho da pessoa."},
        {"k": "conceito", "pergunta": "Quais competições do Kaggle são boas para começar?",
         "opcoes": ["As de aprendizado (Getting Started) e as encerradas, lendo os notebooks premiados", "Só as de prêmio alto", "Nenhuma: o Kaggle é só para especialistas", "Só as que têm milhares de equipes de ponta"],
         "correta": 0,
         "porques": ["", "As de prêmio alto são as mais disputadas.", "Há competições para iniciantes.", "As de equipes de ponta são as mais difíceis."],
         "passos": ["As de aprendizado são feitas para começar.",
                    "Nas encerradas, as melhores soluções estão explicadas."],
         "x": "Nas encerradas, as melhores soluções já estão explicadas: é uma aula grátis."},
    ],

    # ------------------------------------------------------------------ Inglês técnico
    "Inglês técnico": [
        {"k": "saida", "pergunta": "Um glossário pessoal com os termos que mais aparecem na documentação. O que aparece?",
         "codigo": c('''
            glossario = {"bottleneck": "gargalo", "throughput": "vazão", "deprecated": "obsoleto (vai ser removido)", "trade-off": "troca, compromisso"}
            print(glossario["bottleneck"], "|", glossario["deprecated"])
         '''),
         "opcoes": ["gargalo | obsoleto (vai ser removido)", "vazão | troca, compromisso", "gargalo | vazão", "obsoleto (vai ser removido) | gargalo"],
         "correta": 0,
         "porques": ["", "Esses são throughput e trade-off.", "O segundo é deprecated.", "Está invertido."],
         "passos": ["bottleneck = gargalo.",
                    "deprecated = obsoleto (vai ser removido).",
                    "Sai <code>gargalo | obsoleto (vai ser removido)</code>."],
         "x": "Monte o seu glossário conforme lê: em poucas semanas, os termos frequentes deixam de travar a leitura."},
        {"k": "saida", "pergunta": "Mensagens de commit em inglês costumam ter até 50 caracteres na primeira linha. Conferindo duas, o que aparece?",
         "codigo": c('''
            mensagens = ["Add input validation to /predict", "fixed some stuff and also changed many other things in the code"]
            print([len(m) <= 50 for m in mensagens])
         '''),
         "opcoes": ["[True, False]", "[True, True]", "[False, False]", "[False, True]"],
         "correta": 0,
         "porques": ["", "A segunda passa de 50 caracteres.", "A primeira tem 32 caracteres.", "Está invertido."],
         "passos": ["A primeira tem 32 caracteres: cabe.",
                    "A segunda tem mais de 50: não cabe.",
                    "Sai <code>[True, False]</code>."],
         "x": "O padrão é o imperativo curto (\"Add…\", \"Fix…\", \"Remove…\"), dizendo o que o commit faz. Os detalhes vão no corpo da mensagem."},
        {"k": "lacuna", "pergunta": "Ler um artigo em camadas, do mais rápido ao mais detalhado. Complete a última camada.",
         "codigo": c('''
            camadas = ["título e resumo (abstract)", "figuras e tabelas", "conclusão", "____"]
            print(camadas[-1].startswith("métodos"))
         '''),
         "opcoes": ["métodos, se ainda valer a pena", "agradecimentos", "referências bibliográficas", "a capa"], "correta": 0, "saida": "True",
         "porques": ["", "Agradecimentos não ensinam o método.", "Referências são consulta, e não leitura.", "A capa vem antes de tudo."],
         "passos": ["Título, resumo, figuras e conclusão dizem se o artigo serve.",
                    "Se servir, vá aos métodos.",
                    "Sai <code>True</code>."],
         "x": "Título, resumo, figuras e conclusão já dizem se o artigo serve para você. Só então vale entrar nos métodos."},
        {"k": "conceito", "pergunta": "\"Bottleneck\" significa:",
         "opcoes": ["Gargalo: a parte que limita a velocidade do sistema", "Garrafa", "Erro de digitação", "Cópia de segurança"],
         "correta": 0,
         "porques": ["", "Garrafa seria \"bottle\".", "Não é erro de digitação.", "Cópia de segurança é \"backup\"."],
         "passos": ["Bottleneck é o gargalo da garrafa.",
                    "No sistema, é a parte que limita a velocidade."],
         "x": "\"The bottleneck is the database\": é o banco que segura o resto."},
        {"k": "conceito", "pergunta": "Como ler documentação técnica em inglês com eficiência?",
         "opcoes": ["Todo dia um pouco, começando pelos exemplos de código e consultando só as palavras que travam o sentido", "Traduzindo palavra por palavra", "Esperando ficar fluente para começar", "Lendo só traduções automáticas"],
         "correta": 0,
         "porques": ["", "Palavra por palavra cansa e perde o sentido.", "Esperar a fluência atrasa tudo.", "Traduções automáticas erram termos técnicos."],
         "passos": ["Leia um pouco todo dia.",
                    "Os exemplos de código dão contexto ao texto."],
         "x": "Os exemplos de código são a parte mais fácil de entender e dão contexto ao texto em volta."},
        {"k": "conceito", "pergunta": "Numa reunião, você não entendeu uma explicação. Qual frase pede para a pessoa explicar de outro jeito?",
         "opcoes": ["\"Could you rephrase that, please?\"", "\"Repeat!\"", "\"I don't care.\"", "\"Next slide.\""],
         "correta": 0,
         "porques": ["", "\"Repeat!\" soa como ordem.", "\"I don't care\" é grosseiro.", "\"Next slide\" muda de assunto."],
         "passos": ["Pedir de forma educada usa \"Could you…, please?\".",
                    "\"Rephrase\" pede outra forma de explicar."],
         "x": "\"Could you…, please?\" é a forma educada e comum de pedir algo no trabalho."},
        {"k": "conceito", "pergunta": "Qual título de issue é mais útil?",
         "opcoes": ["\"Crash when /predict receives an empty list\"", "\"It doesn't work\"", "\"Help!!!\"", "\"Bug\""],
         "correta": 0,
         "porques": ["", "\"Não funciona\" não diz o quê.", "\"Help\" não diz nada.", "\"Bug\" não diz onde."],
         "passos": ["Um bom título diz o que acontece e quando.",
                    "\"Crash when /predict receives an empty list\" diz os dois."],
         "x": "Um bom título diz o que acontece e quando: quem lê já sabe por onde começar."},
        {"k": "conceito", "pergunta": "\"This function is deprecated\" quer dizer:",
         "opcoes": ["Ainda funciona, mas vai ser removida: troque pela alternativa indicada", "Está quebrada", "É nova", "É mais rápida"],
         "correta": 0,
         "porques": ["", "Ela ainda funciona.", "É o contrário: está de saída.", "Não diz nada sobre velocidade."],
         "passos": ["Deprecated: vai ser removida.",
                    "Ainda funciona, mas é hora de trocar."],
         "x": "Avisos de deprecated são o prazo para atualizar o código antes que ele pare de funcionar."},
        {"k": "conceito", "pergunta": "\"Throughput\" e \"latency\" medem:",
         "opcoes": ["Quantos pedidos o sistema processa por segundo, e quanto cada um demora", "A mesma coisa", "O tamanho do modelo e a memória", "O custo e o lucro"],
         "correta": 0,
         "porques": ["", "São medidas diferentes.", "Não são tamanho nem memória.", "Não são dinheiro."],
         "passos": ["Throughput: quantos pedidos por segundo.",
                    "Latency: quanto cada pedido demora."],
         "x": "Dá para ter vazão alta com latência alta (processamento em lote), ou o contrário."},
        {"k": "conceito", "pergunta": "Como descrever um erro numa issue em inglês?",
         "codigo": c('''
            **Steps to reproduce**
            1. Run `python app.py`
            2. Send POST /predict with {"area": -1}

            **Expected:** 422 with a validation message
            **Actual:** 500 Internal Server Error
         '''),
         "opcoes": ["Passos para reproduzir, o esperado e o que aconteceu, com o comando e a mensagem de erro", "Só \"not working\"", "Um print da tela inteira, sem texto", "Um áudio explicando"],
         "correta": 0,
         "porques": ["", "\"Not working\" não ajuda a reproduzir.", "Print sem texto não tem os passos.", "Áudio não dá para copiar."],
         "passos": ["Passos, esperado e obtido.",
                    "Com o comando e a mensagem, qualquer um reproduz."],
         "x": "Com passos, esperado e obtido, qualquer pessoa reproduz o problema, e a correção sai bem mais rápido."},
    ],

    # ------------------------------------------------------------------ Design de sistemas
    "Design de sistemas de ML e LLM (entrevistas)": [
        {"k": "saida", "pergunta": "50 mil mensagens por dia, com pico de 3 vezes a média. Quantas requisições por segundo, em média e no pico?",
         "codigo": c('''
            mensagens_por_dia, pico = 50_000, 3
            media_rps = mensagens_por_dia / 86_400
            print(round(media_rps, 2), round(media_rps * pico, 1))
         '''),
         "opcoes": ["0.58 1.7", "50000 150000", "0.58 0.58", "5.8 17.4"],
         "correta": 0,
         "porques": ["", "Isso são mensagens por dia.", "O pico é 3 vezes a média.", "Isso é 10 vezes mais."],
         "passos": ["Um dia tem 86.400 segundos.",
                    "50.000 / 86.400 ≈ 0.58 por segundo.",
                    "Pico: 0.58 × 3 ≈ 1.7."],
         "x": "Um dia tem 86.400 segundos. Contas assim, feitas antes de desenhar a arquitetura, mostram se você precisa de uma máquina ou de cem."},
        {"k": "saida", "pergunta": "O custo diário e mensal desse sistema, com 2 mil tokens de entrada e 300 de saída por mensagem. O que aparece?",
         "codigo": c('''
            mensagens_por_dia = 50_000
            tokens_entrada, tokens_saida = 2_000, 300
            preco_in, preco_out = 1.0, 4.0              # reais por milhão de tokens (exemplo)
            custo_dia = mensagens_por_dia * (tokens_entrada * preco_in + tokens_saida * preco_out) / 1e6
            print(round(custo_dia, 2), round(custo_dia * 30, 2))
         '''),
         "opcoes": ["160.0 4800.0", "100.0 3000.0", "3200.0 96000.0", "160.0 160.0"],
         "correta": 0,
         "porques": ["", "100 conta só a entrada.", "Faltou dividir por 1e6.", "O mês tem 30 dias."],
         "passos": ["Por mensagem: 2000 × 1 + 300 × 4 = 3200 (por milhão).",
                    "× 50.000 / 1e6 = 160 por dia.",
                    "× 30 = 4800."],
         "x": "Com o custo na mão, as trocas ficam claras: um cache, um modelo menor para perguntas simples ou um prompt mais curto valem quanto por mês?"},
        {"k": "saida", "pergunta": "Se 30% das perguntas se repetem e são respondidas por um cache, sem chamar o modelo, quanto sobra do custo mensal?",
         "codigo": c('''
            custo_sem_cache = 4800.0
            taxa_acerto_cache = 0.3
            print(round(custo_sem_cache * (1 - taxa_acerto_cache), 2))
         '''),
         "opcoes": ["3360.0", "1440.0", "4800.0", "4500.0"],
         "correta": 0,
         "porques": ["", "1440 é a parte economizada.", "O cache reduz o custo.", "O cache tira 30%, e não 300."],
         "passos": ["Sobra 1 − 0.3 = 70%.",
                    "4800 × 0.7.",
                    "Sai <code>3360.0</code>."],
         "x": "Perguntas frequentes (\"qual o horário?\") não precisam de uma chamada nova. O cache corta custo e latência de uma vez."},
        {"k": "saida", "pergunta": "O roteiro de 6 passos para perguntas de design. Qual o primeiro passo, e em que posição entra a arquitetura?",
         "codigo": c('''
            passos = ["requisitos", "métricas", "dados", "arquitetura", "avaliação", "produção"]
            print(passos[0], passos.index("arquitetura") + 1)
         '''),
         "opcoes": ["requisitos 4", "arquitetura 1", "dados 3", "requisitos 6"],
         "correta": 0,
         "porques": ["", "O primeiro é requisitos.", "Dados é o 3º.", "Arquitetura é o 4º."],
         "passos": ["O primeiro passo é requisitos.",
                    "Arquitetura está na posição 3 (contando do 0).",
                    "+1: <code>requisitos 4</code>."],
         "x": "Começar pela arquitetura é o erro mais comum. Primeiro entenda o problema e como medir o sucesso; a arquitetura sai disso."},
        {"k": "lacuna", "pergunta": "Complete o número de segundos de um dia, para converter mensagens por dia em requisições por segundo.",
         "codigo": c('''
            mensagens_por_dia = 86_400
            print(mensagens_por_dia / (24 ____ 60 * 60))
         '''),
         "opcoes": ["*", "+", "-", "/"], "correta": 0, "saida": "1.0",
         "porques": ["", "24 + 3600 não é o dia.", "24 − 3600 é negativo.", "24 / 60 × 60 = 24."],
         "passos": ["24 × 60 × 60 = 86.400 segundos.",
                    "86.400 / 86.400.",
                    "Sai <code>1.0</code>."],
         "x": "86.400 mensagens por dia dão, em média, uma por segundo: um número fácil de guardar para estimativas rápidas."},
        {"k": "lacuna", "pergunta": "Orçamento de latência: a resposta tem 2 segundos para começar a aparecer. Quanto sobra depois das etapas? Complete.",
         "codigo": c('''
            orcamento_ms = 2000
            etapas = {"busca": 150, "rerank": 250, "primeiro token": 700}
            sobra = orcamento_ms - ____(etapas.values())
            print(sobra)
         '''),
         "opcoes": ["sum", "max", "min", "len"], "correta": 0, "saida": "900",
         "porques": ["", "<code>max</code> desconta só a maior etapa.", "<code>min</code> desconta só a menor.", "<code>len</code> conta etapas."],
         "passos": ["Etapas: 150 + 250 + 700 = 1100.",
                    "2000 − 1100.",
                    "Sai <code>900</code>."],
         "x": "Dividir o tempo entre as etapas mostra onde cortar: talvez o reranker não caiba no orçamento, ou a busca precise de cache."},
        {"k": "erro", "pergunta": "No pico, o sistema recebe cerca de 1,7 requisição por segundo. Em qual linha está o erro?",
         "codigo": c('''
            mensagens_por_dia, pico = 50_000, 3
            rps_pico = mensagens_por_dia / 24 * pico
            print(round(rps_pico, 1))
         '''),
         "linha": 2, "correcao": "rps_pico = mensagens_por_dia / 86_400 * pico", "saida": "1.7",
         "passos": ["Na linha 2, dividir por 24 dá por hora: 6250.",
                    "Por segundo: ÷ 86.400.",
                    "50.000 / 86.400 × 3 ≈ <code>1.7</code>."],
         "x": "Dividir por 24 dá mensagens por hora, não por segundo. Um erro de unidade desses superdimensiona a arquitetura milhares de vezes."},
        {"k": "erro", "pergunta": "O custo precisa somar os tokens de entrada e os de saída. Em qual linha está o erro?",
         "codigo": c('''
            mensagens, entrada, saida = 1_000, 2_000, 500
            preco_in, preco_out = 1.0, 4.0
            custo = mensagens * entrada * preco_in / 1e6
            print(custo)
         '''),
         "linha": 3, "correcao": "custo = mensagens * (entrada * preco_in + saida * preco_out) / 1e6", "saida": "4.0",
         "passos": ["Na linha 3, só a entrada: 2.0.",
                    "A saída: 1000 × 500 × 4 / 1e6 = 2.0.",
                    "Total: <code>4.0</code>."],
         "x": "Aqui, a saída é metade do custo. Esquecê-la erra a estimativa pela metade."},
        {"k": "conceito", "pergunta": "Qual é o primeiro passo numa pergunta de design de sistemas?",
         "opcoes": ["Esclarecer os requisitos: o que o sistema faz, para quem, com que volume e com quais limites", "Desenhar os servidores", "Escolher o modelo mais caro", "Escrever o código"],
         "correta": 0,
         "porques": ["", "Desenhar antes de entender resolve o problema errado.", "O modelo vem depois.", "Código vem bem depois."],
         "passos": ["Pergunte o que o sistema faz, para quem e com que volume.",
                    "A arquitetura sai das respostas."],
         "x": "Perguntar antes de desenhar mostra método, e evita resolver o problema errado."},
        {"k": "conceito", "pergunta": "O entrevistador pergunta: \"e se o provedor do LLM cair?\". Qual resposta mostra mais maturidade?",
         "opcoes": ["Um plano: tentativas com backoff, um modelo alternativo, respostas em cache e uma mensagem clara para o usuário", "\"Isso não acontece\"", "\"Aí o sistema para\"", "\"Contrato o plano mais caro\""],
         "correta": 0,
         "porques": ["", "Provedores caem.", "Parar tudo não é plano.", "Pagar mais não evita queda."],
         "passos": ["Assuma que vai cair.",
                    "Tenha tentativas, alternativa, cache e mensagem clara."],
         "x": "Falar das falhas e das trocas (custo × qualidade × latência) é o que separa um desenho de brinquedo de um de produção."},
    ],
}
