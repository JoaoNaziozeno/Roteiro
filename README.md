# Roteiro de Estudo: do zero à IA

Plataforma pessoal de estudos em português, do primeiro `print` até modelos de IA. O conteúdo é gerado por scripts Python e publicado como um site estático.

- **312 tópicos** em 3 trilhas: Inteligência Artificial (187), Matemática (44) e Inglês (81). 14 deles são opcionais.
- **2.310 questões de treino**, com explicação detalhada depois de cada resposta.
- Aulas visuais com etapas, exercícios, laboratórios interativos e revisão espaçada.

## O que tem no site

| Página | O que faz |
|---|---|
| `index.html` | Hub Central: as 3 trilhas, a Jornada (progresso ponderado), o próximo passo e o login |
| `ia.html`, `matematica.html`, `ingles.html` | Uma trilha cada. Cada aula abre como uma página própria (`#aula/<id>`), com vídeo, abas (Visão geral, Aula visual, Treino, Recursos) e o caderno ao lado |
| `revisoes.html` | Agenda de revisões e revisão ativa com cartões |
| `projetos.html` | Projetos e portfólio |
| `admin.html` | Painel do administrador: convidar alunos, acompanhar o progresso, auditoria |

## Como funciona

```
scripts Python (build_ecosystem.py e módulos)  ──►  páginas HTML + JSON (treino, cartões)
                                                      │
          GitHub Pages (main) ◄────────────────────────┘
                 │  login, convites e sincronização do progresso
                 ▼
  AWS Lambda (aws_lambda_dynamodb.py) ──► DynamoDB (contas e progresso)
                                     └──► Amazon SES (convites e recuperação de senha)
```

- **Login por e-mail:** a Lambda confere a senha (PBKDF2) e devolve um token assinado com `TOKEN_SECRET`. Novos alunos entram por convite do admin, enviado pelo SES.
- **Progresso:** fica no navegador e é sincronizado com o DynamoDB pela Lambda.
- **Deploy do login:** passo a passo em [`docs/DEPLOY_LOGIN.md`](docs/DEPLOY_LOGIN.md).
- O `build_ecosystem.py` também monta `dist_deploy/` e `roteiro_aws_deploy.zip`, um pacote do site para hospedar em S3/CloudFront. Os dois ficam fora do git.

## Rodar localmente

Requisitos: Python 3.10+ e, se quiser Postgres, Docker.

1. **Crie o `.env`** a partir do modelo. Ele nunca vai para o git.
   ```bash
   cp .env.example .env
   ```
   Preencha pelo menos `DB_PASSWORD` e `TOKEN_SECRET`:
   ```bash
   python -c "import secrets; print(secrets.token_urlsafe(24))"   # DB_PASSWORD
   python -c "import secrets; print(secrets.token_hex(32))"       # TOKEN_SECRET
   ```

2. **Gere as páginas** (opcional: as páginas geradas já estão no repositório).
   ```bash
   python -X utf8 build_ecosystem.py
   ```

3. **Banco (opcional).** Sem Postgres, o servidor usa SQLite (`roteiro.db`, fora do git).
   ```bash
   docker compose up -d      # Postgres 16 só em 127.0.0.1:5432, senha vinda do .env
   pip install -r requirements.txt
   ```

4. **Suba o site.**
   ```bash
   python -X utf8 server.py          # http://localhost:8000
   ```

5. **Login de teste sem AWS (opcional).** Em outro terminal:
   ```bash
   python -X utf8 dev_lambda_server.py   # http://localhost:8787, contas em dev_accounts.json
   ```
   No site, em *Menu da conta → Sincronização na nuvem*, use `http://localhost:8787/`. Ele lê o `TOKEN_SECRET` do `.env`, então o token desse login também vale na API local.

   Para só olhar o site, o usuário de teste `joao@roteiro.ia` entra sem senha em `localhost`. Ele guarda tudo no navegador e não usa a API.

### API local (`server.py`)

Todas as rotas exigem `Authorization: Bearer <token do login>`. Sem token válido a resposta é `401`. O usuário vem do token; o cliente não escolhe o `user_id`.

| Método | Rota | Descrição |
|---|---|---|
| `GET` | `/api/status` | Banco em uso e total de tópicos concluídos |
| `GET` | `/api/phases` | Fases, grupos e tópicos |
| `GET` | `/api/progress` | Progresso e anotações de quem está logado |
| `POST` | `/api/progress` | Salva um tópico |
| `POST` | `/api/progress/bulk` | Salva vários tópicos |
| `POST` | `/api/progress/clear` | Apaga o progresso de quem está logado |

O servidor escuta só em `127.0.0.1`, aceita CORS só das origens em `ALLOWED_ORIGINS` e não entrega pela web `.env`, bancos, código Python, pacotes nem pastas ocultas.

## Testes

```bash
python -X utf8 -m unittest discover -p "test_*.py"
python -X utf8 metrics_js.py && node test_metrics.js
```

O GitHub Actions roda os mesmos testes em cada PR (`.github/workflows/testes.yml`).

## Segurança

- Segredos ficam no `.env` local ou nas variáveis da Lambda, nunca no git.
- Se um segredo vazar, troque-o primeiro e só depois limpe o histórico. O `TOKEN_SECRET` da Lambda desconecta todo mundo ao ser trocado.

## Organização

A raiz ainda é plana. O plano para separar em `app/`, `content/`, `scripts/`, `deploy/` e `tests/` está em [`REFACTOR.md`](REFACTOR.md).

## Licença

[MIT](LICENSE)
