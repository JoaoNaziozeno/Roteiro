# Plano de organização do repositório

Proposta apenas. Nenhum arquivo foi movido. Cada etapa abaixo é um PR pequeno, com os testes passando antes de seguir para a próxima.

## Situação hoje

- A raiz é plana: cerca de 140 arquivos versionados, misturando gerador, conteúdo das aulas, bancos de questões, páginas geradas, back-end, deploy e testes.
- `index.html` tem cerca de 7.200 linhas e 390 KB, mas **não é editado à mão**: o `build_ecosystem.py` o monta a partir de um template grande (`html_template`) e de módulos (`hub_journey.py`, `hub_conquistas.py`, `auth_aws_sync.py`, `design_v2.py` e outros). Dividir o `index.html` significa dividir esse template, não o arquivo gerado.
- O GitHub Pages publica a raiz da `main`. Por isso as páginas geradas (`*.html`, `treino_*.json`, `revisao_cartoes.json`) precisam continuar acessíveis no mesmo endereço, ou o Pages precisa passar a publicar uma pasta.

## Estrutura proposta

```
app/            site publicado (o que o GitHub Pages serve)
  index.html, ia.html, matematica.html, ingles.html, revisoes.html, projetos.html, admin.html
  data/         treino_ia.json, treino_mat.json, revisao_cartoes.json
  favicon.svg, metrics.js
content/        conteúdo das aulas e questões (só dados)
  ia/           ia_f1a.py … ia_f7_novos.py, trilha_guanabara.py
  matematica/   math_guides_mod*.py, math_lessons_v2_*.py
  ingles/       en_m*.py, english_playlist.json
  treino/       treino_ia_*.py, treino_mat_*.py, treino_contas*.py
  curriculo.py, videos_conferidos.json, seed_data.json
scripts/        geração das páginas
  build_ecosystem.py (ponto de entrada)
  build/        listing_generator.py, studio_js.py, studio_css.py, modal_ui.py, design_v2.py,
                hub_journey.py, hub_conquistas.py, auth_aws_sync.py, review_*.py, treino*.py, …
  tools/        check_links.py, validate_lessons.py, treino_checagem.py, apply_*.py, patch_*.py
deploy/         back-end e infraestrutura
  lambda/       aws_lambda_dynamodb.py, criar_admin.py, verificar_deploy.py
  local/        server.py, dev_lambda_server.py, docker-compose.yml, schema.sql, seed.sql
tests/          test_*.py, test_metrics.js
docs/           DEPLOY_LOGIN.md, REFACTOR.md
```

## Etapas

1. **Caminhos centralizados.** Criar um `paths.py` com as pastas de saída e de conteúdo. Trocar os `os.path.join(base_dir, ...)` espalhados por ele. Nada muda de lugar ainda.
2. **Testes em `tests/`.** Mover os `test_*.py` e ajustar o `sys.path` e o CI (`discover -s tests`). É a mudança com menos risco e prova que os imports aguentam a mudança.
3. **Conteúdo em `content/`.** Mover os módulos de aulas e questões e transformar `content/` em pacote. Conferir com `validate_lessons.py` e `treino_checagem.py` que os 312 tópicos e as 2.310 questões continuam idênticos (comparar os JSON gerados antes e depois).
4. **Gerador em `scripts/`.** Mover os módulos de build. O `build_ecosystem.py` continua sendo o único ponto de entrada.
5. **Saída em `app/`.** Fazer o build escrever em `app/` e mudar o GitHub Pages para publicar `app/` (ou uma GitHub Action que publica a pasta). Manter redirecionamentos dos endereços antigos (`ia.html` etc.) durante um tempo, porque links e favoritos dos alunos apontam para a raiz.
6. **Back-end em `deploy/`.** Mover Lambda e servidor local. O `server.py` passa a servir `app/` em vez da raiz, o que também reduz o que ele consegue expor.
7. **Dividir o template do Hub.** Quebrar o `html_template` do `build_ecosystem.py` em partes (`hub/layout.html`, `hub/login.html`, `hub/trilhas.html`, CSS e JS em arquivos próprios), montadas pelo build. O `index.html` gerado continua um arquivo só, para não mudar o deploy.

## Cuidados

- Os ids dos tópicos (`ia-0-0-0` …) são a chave do progresso dos alunos no navegador e no DynamoDB: nenhuma etapa pode mudá-los.
- Comparar o HTML gerado antes e depois de cada etapa (deve sair idêntico até a etapa 5).
- Uma etapa por PR, com os testes e a conferência visual das trilhas.
