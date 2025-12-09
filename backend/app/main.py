from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os

from app.api.v1.routers import produtos, auth
from app.core.config import settings
from app.db.database import engine
from app.models import Base

# Criar tabelas
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Sistema de Cadastro de Produtos",
    description="API completa para CRUD de produtos",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Servir arquivos estáticos (uploads)
if not os.path.exists(settings.UPLOAD_DIR):
    os.makedirs(settings.UPLOAD_DIR)

app.mount("/uploads", StaticFiles(directory=settings.UPLOAD_DIR), name="uploads")

# Rotas
app.include_router(auth.router, prefix="/api/v1/auth", tags=["Autenticação"])
app.include_router(produtos.router, prefix="/api/v1/produtos", tags=["Produtos"])


@app.get("/")
async def root():
    return {"message": "API de Cadastro de Produtos", "version": "1.0.0"}


@app.get("/health")
async def health():
    return {"status": "ok"}

