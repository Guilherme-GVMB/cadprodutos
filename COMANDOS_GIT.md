# 📦 Comandos Git - Enviar Projeto para Repositório

## 🚀 Opção 1: Criar um novo repositório no GitHub/GitLab

### 1. Inicializar o repositório Git localmente

```bash
cd /home/n/bancoconect
git init
```

### 2. Adicionar todos os arquivos

```bash
git add .
```

### 3. Fazer o primeiro commit

```bash
git commit -m "feat: Sistema completo de CRUD de produtos com FastAPI e React"
```

### 4. Adicionar o repositório remoto

**GitHub:**
```bash
git remote add origin https://github.com/Guilherme-GVMB/cadprodutos.git
```

**GitLab:**
```bash
git remote add origin https://gitlab.com/SEU_USUARIO/SEU_REPOSITORIO.git
```

### 5. Enviar para o repositório remoto

```bash
# Primeira vez (criar branch main)
git branch -M main
git push -u origin main
```

---

## 🔄 Opção 2: Repositório já existe

### 1. Clonar o repositório (se ainda não tiver)

```bash
git clone hhttps://github.com/Guilherme-GVMB/cadprodutos.git
cd SEU_REPOSITORIO
```

### 2. Copiar os arquivos do projeto para o diretório clonado

```bash
# Se você já está no diretório do projeto
# Copie os arquivos para o diretório clonado
```

### 3. Adicionar e commitar

```bash
git add .
git commit -m "feat: Sistema completo de CRUD de produtos com FastAPI e React"
```

### 4. Enviar para o repositório

```bash
git push origin main
```

---

## 📝 Comandos Úteis

### Ver status dos arquivos

```bash
git status
```

### Ver diferenças antes de commitar

```bash
git diff
```

### Ver histórico de commits

```bash
git log --oneline
```

### Adicionar arquivos específicos

```bash
git add backend/
git add frontend/
git add docker-compose.yml
git add README.md
```

### Fazer commit com mensagem detalhada

```bash
git commit -m "feat: Sistema completo de CRUD de produtos

- Backend FastAPI com autenticação JWT
- Frontend React + Vite + TypeScript + Tailwind
- Docker Compose com PostgreSQL e PgAdmin
- Migrations com Alembic
- Testes unitários
- Documentação completa"
```

### Atualizar repositório remoto

```bash
git pull origin main
```

### Criar uma nova branch

```bash
git checkout -b develop
git push -u origin develop
```

---

## ⚠️ Importante

### Arquivos que NÃO serão enviados (devido ao .gitignore)

- `.env` (variáveis de ambiente)
- `node_modules/` (dependências Node)
- `__pycache__/` (cache Python)
- `venv/` ou `env/` (ambiente virtual Python)
- `uploads/` (arquivos enviados pelos usuários)
- Arquivos de log

### Arquivos que SERÃO enviados

- Todo o código fonte
- `docker-compose.yml`
- `requirements.txt` e `package.json`
- `README.md` e documentação
- Migrations do Alembic
- Testes

---

## 🔐 Configuração Inicial do Git (se necessário)

### Configurar nome e email

```bash
git config --global user.name "Seu Nome"
git config --global user.email "seu.email@example.com"
```

### Verificar configuração

```bash
git config --list
```

---

## 🎯 Sequência Completa (Novo Repositório)

```bash
# 1. Inicializar
git init

# 2. Adicionar arquivos
git add .

# 3. Primeiro commit
git commit -m "feat: Sistema completo de CRUD de produtos"

# 4. Adicionar remote (substitua pela URL do seu repositório)
git remote add origin https://github.com/Guilherme-GVMB/cadprodutos.git

# 5. Renomear branch para main
git branch -M main

# 6. Enviar para o GitHub/GitLab
git push -u origin main
```

---

## 🔄 Atualizações Futuras

Quando fizer alterações no código:

```bash
# 1. Ver o que mudou
git status

# 2. Adicionar mudanças
git add .

# 3. Fazer commit
git commit -m "descrição das mudanças"

# 4. Enviar para o repositório
git push origin main
```

---

## 📚 Convenções de Commit

Use mensagens descritivas:

- `feat:` - Nova funcionalidade
- `fix:` - Correção de bug
- `docs:` - Documentação
- `style:` - Formatação
- `refactor:` - Refatoração
- `test:` - Testes
- `chore:` - Manutenção

Exemplo:
```bash
git commit -m "feat: adiciona filtro por classe na listagem de produtos"
git commit -m "fix: corrige validação de demanda mensal"
git commit -m "docs: atualiza instruções de instalação"
```

