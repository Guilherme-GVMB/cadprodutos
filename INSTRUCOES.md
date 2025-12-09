# Instruções de Instalação e Uso

## 🚀 Início Rápido com Docker

### 1. Subir todos os serviços

```bash
docker-compose up -d
```

### 2. Aguardar inicialização

Aguarde alguns segundos para:
- Banco de dados inicializar
- Migrations serem executadas
- Usuário admin ser criado

### 3. Acessar a aplicação

- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **Swagger Docs**: http://localhost:8000/docs
- **PgAdmin**: http://localhost:5050

### 4. Fazer login

- **Username**: admin
- **Password**: admin123

## 📝 Comandos Úteis

### Ver logs

```bash
# Todos os serviços
docker-compose logs -f

# Apenas backend
docker-compose logs -f backend

# Apenas frontend
docker-compose logs -f frontend
```

### Parar serviços

```bash
docker-compose down
```

### Parar e remover volumes (limpar banco)

```bash
docker-compose down -v
```

### Rebuild após mudanças

```bash
docker-compose up -d --build
```

## 🔧 Desenvolvimento Local

### Backend

1. **Criar ambiente virtual**

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

2. **Instalar dependências**

```bash
pip install -r requirements.txt
```

3. **Configurar .env**

Copie `.env.example` para `.env` e ajuste se necessário.

4. **Rodar migrations**

```bash
alembic upgrade head
```

5. **Criar usuário admin**

```bash
python scripts/create_admin.py
```

6. **Iniciar servidor**

```bash
uvicorn app.main:app --reload
```

### Frontend

1. **Instalar dependências**

```bash
cd frontend
npm install
```

2. **Configurar .env**

Crie `.env` com:
```
VITE_API_URL=http://localhost:8000
```

3. **Iniciar servidor**

```bash
npm run dev
```

## 🧪 Testes

### Rodar testes do backend

```bash
cd backend
pytest
```

### Rodar testes com cobertura

```bash
pytest --cov=app tests/
```

## 🗄️ Usando PgAdmin

1. Acesse http://localhost:5050
2. Login:
   - Email: admin@admin.com
   - Senha: admin
3. Adicione novo servidor:
   - Nome: Produtos DB
   - Host: db
   - Port: 5432
   - Username: postgres
   - Password: postgres

## 📦 Estrutura de Pastas

```
bancoconect/
├── backend/          # API FastAPI
│   ├── app/         # Código da aplicação
│   ├── alembic/     # Migrations
│   ├── scripts/     # Scripts auxiliares
│   └── tests/       # Testes
├── frontend/        # React + Vite
│   └── src/         # Código fonte
└── docker-compose.yml
```

## 🔐 Segurança

⚠️ **IMPORTANTE**: Antes de colocar em produção:

1. Altere `JWT_SECRET` no `.env`
2. Altere credenciais do banco de dados
3. Altere credenciais do usuário admin
4. Configure HTTPS
5. Revise configurações de CORS
6. Configure rate limiting
7. Adicione validações adicionais

## 🐛 Problemas Comuns

### Erro: "Port already in use"

Pare o serviço que está usando a porta ou altere a porta no `docker-compose.yml`.

### Erro: "Database connection failed"

Verifique se o PostgreSQL está rodando e se as credenciais estão corretas.

### Erro: "Module not found"

Execute `pip install -r requirements.txt` novamente.

### Erro: "CORS error"

Verifique se `CORS_ORIGINS` no `.env` inclui a URL do frontend.

## 📚 Documentação da API

Acesse http://localhost:8000/docs para ver a documentação interativa (Swagger).

## 🎯 Próximos Passos

- [ ] Adicionar mais testes
- [ ] Implementar refresh token automático
- [ ] Adicionar validações de negócio
- [ ] Implementar cache
- [ ] Adicionar logging estruturado
- [ ] Configurar CI/CD
- [ ] Adicionar monitoramento

