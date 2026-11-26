Atue como um Engenheiro de DevSecOps Sênior especialista em segurança de repositórios e Git.

Preciso preparar e realizar o envio seguro do nosso projeto acadêmico do IFMT para um repositório no GitHub. É CRÍTICO que nenhuma chave de API, segredo JWT, senha de banco de dados ou dado sensível seja exposto no histórico do Git.

### Contexto do Projeto
- **Projeto:** Sistema Dinâmico de Gerenciamento de Rotinas (Estudantil IFMT, Doméstica e Trabalho)
- **Autores:** João Eduardo Sousa Ferreira e Lara Ohana Rodrigues Galvão (3º Ano B)
- **Orientador:** Prof. Carlos David Rocha de Souza
- **Instituição:** IFMT Campus Barra do Garças | **Disciplina:** Desenvolvimento Web
- **Tecnologias:** Python (MVC), React, SQLite e `.env` para configurações.

---

### Executar os Seguintes Passos de Segurança:

#### 1. Varredura do Código Fonte (Secret Detection)
- Varra todo o diretório do Backend e Frontend em busca de strings que pareçam credenciais hardcoded (chaves como `CHAVE_SECRETA`, senhas de banco, tokens, URIs com usuário/senha).
- Se encontrar alguma chave em código-fonte, remova-a imediatamente e coloque a leitura via variável de ambiente (`os.getenv` em Python ou `import.meta.env` em React).

#### 2. Criação/Validação do Arquivo `.gitignore`
Gere ou atualize o arquivo `.gitignore` na raiz do repositório para garantir a exclusão de:
- Arquivos de configuração e ambiente (`.env`, `.env.local`, `.env.production`).
- Banco de dados SQLite local (`*.sqlite`, `*.sqlite3`, `*.db`).
- Pastas de dependências e builds (`node_modules/`, `__pycache__/`, `venv/`, `.venv/`, `dist/`, `build/`).
- Arquivos do sistema e IDEs (`.vscode/`, `.idea/`, `.DS_Store`).

#### 3. Criação do `.env.example` Seguro
- Crie um arquivo `api/.env.example` com os nomes EXATOS das variáveis usadas no sistema, preenchidas apenas com valores fictícios/exemplo:
  - `PORTA=5173` (backend FastAPI; frontend Vite usa 3000 — ver `frontend/vite.config.js`)
  - `ORIGEM_PERMITIDA=http://localhost:3000`
  - `CAMINHO_BANCO=db/rotinas.db`
  - `ALGORITMO=HS256`
  - `CHAVE_SECRETA=troque-por-valor-gerado-com-python-secrets-token-hex-32`
  - `MINUTOS_EXPIRACAO_TOKEN=60`
  - `CHAVE_CIFRAGEM_BANCO=troque-por-valor-gerado-com-python-secrets-token-hex-32`
- ATENÇÃO: não inverta as portas (`PORTA` é do backend = 5173; `ORIGEM_PERMITIDA` é do frontend = 3000).
- Nota: `CHAVE_SECRETA`, `ALGORITMO`, `MINUTOS_EXPIRACAO_TOKEN` e `CHAVE_CIFRAGEM_BANCO` estão reservados para autenticação JWT futura — o código atual ainda não os utiliza (nenhum uso fora do `.env`).

#### 4. Verificação do Histórico do Git
- Verifique se os arquivos `.env` ou o arquivo de banco de dados SQLite foram commitados anteriormente no histórico do Git.
- Se já estiverem rastreados pelo Git, forneça os comandos para removê-los do cache do Git (`git rm --cached`) sem apagar o arquivo local.

#### 5. Script/Comandos para Upload Seguro
O repositório JÁ está inicializado e com remoto `origin` configurado (`https://github.com/LARA175/rotinaspessoais.git`). NÃO rode `git init` novamente. Após validar todos os passos acima, use apenas adicionar, commitar e enviar:

Execute a varredura e apresente o relatório de segurança junto com o arquivo `.gitignore` e os comandos necessários.

---

### Relatório de Verificação (01/10/2026)
- **Varredura de segredos:** nenhum segredo hardcoded no código. Backend lê tudo via `os.getenv` (`api/src/app.py`, `api/main.py`, `api/src/config/database.py`); frontend usa `baseURL: '/api'` relativo, sem chaves.
- **`.env` real (`api/.env`):** contém `CHAVE_SECRETA` e `CHAVE_CIFRAGEM_BANCO` verdadeiras — NÃO está rastreado pelo Git e está coberto pelo `.gitignore`. Nunca commitar.
- **Histórico Git:** `api/.env` e `api/db/rotinas.db` nunca foram commitados (verificado com `git log --all --full-history`). Commit `60fd7a9` adicionou apenas `api/.env.example` com placeholders. Nenhum `git rm --cached` necessário.
- **Correções aplicadas nesta revisão:**
  1. `api/.env.example`: corrigidos `PORTA` (3000 → 5173) e `ORIGEM_PERMITIDA` (5173 → 3000) que estavam invertidos, + comentários.
  2. `.gitignore`: adicionados padrões genéricos (`.env`, `frontend/.env`, `*.db`, `*.sqlite*`, `.venv/`, `venv/`) com exceções `!.env.example` / `!api/.env.example`.
  3. Este plano: corrigidos nomes de variáveis do passo 3 e removido `git init` do passo 5.
- **Pendências antes do push:**
  - `plano_git_seguro.md` está untracked — revisar e dar `git add` se quiser versioná-lo.
  - `Doc/promt_documentacao.md` aparece como deletado no `git status` — confirme se a exclusão é intencional (`git rm`) ou restaure (`git restore`).