# Sistema de Cadastro de Produtos

Sistema completo de CRUD para cadastro de produtos com backend em FastAPI, frontend em React + Vite + Tailwind, e PostgreSQL como banco de dados.

## 🚀 Tecnologias

### Backend
- Python 3.10+
- FastAPI
- SQLAlchemy 2.0
- Pydantic v2
- Alembic (migrations)
- JWT Authentication
- PostgreSQL

### Frontend
- React 18
- Vite
- TypeScript
- Tailwind CSS
- React Router
- Axios
- React Hook Form
- React Hot Toast

### Infraestrutura
- Docker & Docker Compose
- PostgreSQL 15
- PgAdmin

## 📋 Pré-requisitos

- Docker e Docker Compose instalados
- Git

## 🐳 Rodando com Docker (Recomendado)

### 1. Clone o repositório

```bash
git clone <seu-repositorio>
cd bancoconect
```

### 2. Inicie os serviços

```bash
docker-compose up -d
```

Isso irá iniciar:
- **Backend**: http://localhost:8000
- **Frontend**: http://localhost:5173
- **PostgreSQL**: localhost:5432
- **PgAdmin**: http://localhost:5050

### 3. Acesse a aplicação

- **Frontend**: http://localhost:5173
- **API Docs (Swagger)**: http://localhost:8000/docs
- **PgAdmin**: http://localhost:5050
  - Email: admin@admin.com
  - Senha: admin

### 4. Credenciais padrão

O sistema cria automaticamente um usuário administrador:
- **Username**: admin
- **Password**: admin123

⚠️ **IMPORTANTE**: Altere essas credenciais em produção!

## 💻 Rodando Localmente (Sem Docker)

### Backend

1. **Instale as dependências**

```bash
cd backend
python -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate
pip install -r requirements.txt
```

2. **Configure o banco de dados**

Crie um arquivo `.env` na pasta `backend`:

```env
DATABASE_URL=postgresql+psycopg2://postgres:postgres@localhost:5432/produtosdb
JWT_SECRET=trocar_depois_por_uma_chave_secreta_muito_segura
JWT_ALGORITHM=HS256
JWT_EXPIRES=30
UPLOAD_DIR=uploads
```

3. **Execute as migrations**

```bash
alembic upgrade head
```

4. **Crie o usuário admin**

```bash
python scripts/create_admin.py
```

5. **Inicie o servidor**

```bash
uvicorn app.main:app --reload
```

O backend estará disponível em http://localhost:8000

### Frontend

1. **Instale as dependências**

```bash
cd frontend
npm install
```

2. **Configure a URL da API**

Crie um arquivo `.env` na pasta `frontend`:

```env
VITE_API_URL=http://localhost:8000
```

3. **Inicie o servidor de desenvolvimento**

```bash
npm run dev
```

O frontend estará disponível em http://localhost:5173

## 📚 Estrutura do Projeto

```
bancoconect/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── v1/
│   │   │       └── routers/
│   │   │           ├── auth.py
│   │   │           └── produtos.py
│   │   ├── auth/
│   │   │   └── dependencies.py
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   └── security.py
│   │   ├── db/
│   │   │   └── database.py
│   │   ├── models/
│   │   │   ├── produto.py
│   │   │   └── usuario.py
│   │   ├── repository/
│   │   │   ├── produto_repository.py
│   │   │   └── usuario_repository.py
│   │   ├── schemas/
│   │   │   ├── produto.py
│   │   │   └── usuario.py
│   │   ├── services/
│   │   │   ├── produto_service.py
│   │   │   └── auth_service.py
│   │   └── main.py
│   ├── alembic/
│   │   ├── versions/
│   │   └── env.py
│   ├── scripts/
│   │   └── create_admin.py
│   ├── Dockerfile
│   ├── requirements.txt
│   └── alembic.ini
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Layout.tsx
│   │   │   └── PrivateRoute.tsx
│   │   ├── contexts/
│   │   │   └── AuthContext.tsx
│   │   ├── pages/
│   │   │   ├── Login.tsx
│   │   │   ├── Dashboard.tsx
│   │   │   ├── ProdutosList.tsx
│   │   │   └── ProdutoForm.tsx
│   │   ├── services/
│   │   │   ├── api.ts
│   │   │   ├── authService.ts
│   │   │   └── produtoService.ts
│   │   ├── App.tsx
│   │   └── main.tsx
│   ├── Dockerfile
│   └── package.json
├── docker-compose.yml
└── README.md
```

## 🔌 Endpoints da API

### Autenticação

- `POST /api/v1/auth/login` - Login
- `POST /api/v1/auth/refresh` - Refresh token

### Produtos

- `GET /api/v1/produtos` - Listar produtos (com filtros e paginação)
- `GET /api/v1/produtos/{id}` - Obter produto por ID
- `POST /api/v1/produtos` - Criar produto
- `PUT /api/v1/produtos/{id}` - Atualizar produto
- `PATCH /api/v1/produtos/{id}` - Atualização parcial
- `DELETE /api/v1/produtos/{id}` - Deletar produto (soft delete)
- `POST /api/v1/produtos/upload` - Upload de imagem

### Parâmetros de Filtro (GET /produtos)

- `page` - Número da página (padrão: 1)
- `page_size` - Itens por página (padrão: 10)
- `nome` - Buscar por nome (busca parcial)
- `filial` - Filtrar por filial
- `classe` - Filtrar por classe
- `status` - Filtrar por status (true/false)

## 🗄️ Modelo de Dados

### Produto

```python
{
  "id": int,
  "nome": string (obrigatório),
  "filial": string,
  "origem_produto": string,
  "descricao_tecnica": string,
  "descricao_auxiliar": string,
  "finalidade": string,
  "tipo_material": string,
  "classe": string,
  "subclasses": string,
  "unidade_medida": string,
  "demanda_mensal": int (>= 0),
  "imagem_url": string,
  "status": bool,
  "criado_em": datetime,
  "atualizado_em": datetime
}
```

## 🧪 Testando a API

### Via Swagger

Acesse http://localhost:8000/docs para ver a documentação interativa da API.

### Via cURL

```bash
# Login
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'

# Listar produtos (substitua TOKEN pelo token recebido)
curl -X GET "http://localhost:8000/api/v1/produtos" \
  -H "Authorization: Bearer TOKEN"
```

## 📝 Migrations

### Criar nova migration

```bash
cd backend
alembic revision --autogenerate -m "descricao da migration"
```

### Aplicar migrations

```bash
alembic upgrade head
```

### Reverter migration

```bash
alembic downgrade -1
```

## 🔐 Segurança

- Autenticação JWT obrigatória para todas as rotas de produtos
- Senhas são hasheadas com bcrypt
- CORS configurado para o frontend
- Validação de dados com Pydantic
- Soft delete para produtos (status = false)

## 🐛 Troubleshooting

### Erro de conexão com o banco

- Verifique se o PostgreSQL está rodando
- Confirme as credenciais no `.env`
- Verifique se o banco `produtosdb` existe

### Erro de CORS

- Verifique se `CORS_ORIGINS` no `.env` inclui a URL do frontend

### Erro ao fazer upload de imagem

- Verifique se o diretório `uploads` existe e tem permissões de escrita
- Verifique o tamanho máximo do arquivo (padrão: 5MB)

## 📄 Licença

Este projeto é de código aberto e está disponível sob a licença MIT.

## 👥 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou pull requests.

## 📧 Contato

Para dúvidas ou suporte, abra uma issue no repositório.

