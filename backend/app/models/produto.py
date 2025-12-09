from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text
from sqlalchemy.sql import func
from app.db.database import Base


class Produto(Base):
    __tablename__ = "produtos"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(255), nullable=False, index=True)
    filial = Column(String(100))
    origem_produto = Column(String(100))
    descricao_tecnica = Column(Text)
    descricao_auxiliar = Column(Text)
    finalidade = Column(String(255))
    tipo_material = Column(String(100))
    classe = Column(String(100), index=True)
    subclasses = Column(String(100))
    unidade_medida = Column(String(50))
    demanda_mensal = Column(Integer, default=0)
    imagem_url = Column(String(500))
    status = Column(Boolean, default=True, index=True)
    criado_em = Column(DateTime(timezone=True), server_default=func.now())
    atualizado_em = Column(DateTime(timezone=True), onupdate=func.now())

