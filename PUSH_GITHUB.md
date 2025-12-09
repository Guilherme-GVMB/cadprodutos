# 🚀 Como Fazer Push para o GitHub

O repositório remoto já foi configurado! Agora você precisa autenticar para fazer o push.

## ✅ Status Atual

- ✅ Repositório Git inicializado
- ✅ Arquivos adicionados e commitados (66 arquivos, 3650 linhas)
- ✅ Remote configurado: https://github.com/Guilherme-GVMB/cadprodutos.git
- ⏳ Aguardando autenticação para push

## 🔐 Opção 1: Personal Access Token (Recomendado)

### 1. Criar um Token no GitHub

1. Acesse: https://github.com/settings/tokens
2. Clique em "Generate new token" → "Generate new token (classic)"
3. Dê um nome (ex: "cadprodutos")
4. Selecione o escopo `repo` (acesso completo aos repositórios)
5. Clique em "Generate token"
6. **Copie o token** (você só verá ele uma vez!)

### 2. Fazer o Push

```bash
cd /home/n/bancoconect
git push -u origin main
```

Quando pedir:
- **Username**: `Guilherme-GVMB`
- **Password**: Cole o token que você copiou (não sua senha do GitHub!)

---

## 🔐 Opção 2: SSH (Mais Seguro)

### 1. Gerar chave SSH (se ainda não tiver)

```bash
ssh-keygen -t ed25519 -C "seu_email@example.com"
```

### 2. Adicionar chave ao GitHub

```bash
cat ~/.ssh/id_ed25519.pub
```

Copie a saída e adicione em: https://github.com/settings/keys

### 3. Alterar remote para SSH

```bash
cd /home/n/bancoconect
git remote set-url origin git@github.com:Guilherme-GVMB/cadprodutos.git
```

### 4. Fazer Push

```bash
git push -u origin main
```

---

## 🔐 Opção 3: GitHub CLI

### 1. Instalar GitHub CLI

```bash
# Ubuntu/Debian
sudo apt install gh

# Ou baixar de: https://cli.github.com/
```

### 2. Fazer login

```bash
gh auth login
```

### 3. Fazer Push

```bash
git push -u origin main
```

---

## ✅ Verificar Status

```bash
# Ver remotes configurados
git remote -v

# Ver commits locais
git log --oneline

# Ver status
git status
```

---

## 📝 Após o Push Bem-Sucedido

Você verá algo como:

```
Enumerating objects: 66, done.
Counting objects: 100% (66/66), done.
Writing objects: 100% (66/66), 150.23 KiB | 2.50 MiB/s, done.
To https://github.com/Guilherme-GVMB/cadprodutos.git
 * [new branch]      main -> main
Branch 'main' set up to track remote branch 'main' from 'origin'.
```

Depois disso, acesse: https://github.com/Guilherme-GVMB/cadprodutos

---

## 🔄 Comandos para Atualizações Futuras

Quando fizer mudanças:

```bash
git add .
git commit -m "descrição das mudanças"
git push origin main
```

---

## ❓ Problemas Comuns

### Erro: "fatal: could not read Username"

- Use Personal Access Token em vez de senha
- Ou configure SSH

### Erro: "Permission denied"

- Verifique se o token tem permissão `repo`
- Verifique se a chave SSH está adicionada ao GitHub

### Erro: "remote origin already exists"

```bash
git remote remove origin
git remote add origin https://github.com/Guilherme-GVMB/cadprodutos.git
```

