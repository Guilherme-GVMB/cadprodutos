from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime


class ProdutoBase(BaseModel):
    nome: str = Field(..., min_length=1, max_length=255)
    filial: Optional[str] = None
    origem_produto: Optional[str] = None
    descricao_tecnica: Optional[str] = None
    descricao_auxiliar: Optional[str] = None
    finalidade: Optional[str] = None
    tipo_material: Optional[str] = None
    classe: Optional[str] = None
    subclasses: Optional[str] = None
    unidade_medida: Optional[str] = None
    demanda_mensal: int = Field(default=0, ge=0)
    imagem_url: Optional[str] = None
    status: bool = Field(default=True)


class ProdutoCreate(ProdutoBase):
    pass


class ProdutoUpdate(BaseModel):
    nome: Optional[str] = Field(None, min_length=1, max_length=255)
    filial: Optional[str] = None
    origem_produto: Optional[str] = None
    descricao_tecnica: Optional[str] = None
    descricao_auxiliar: Optional[str] = None
    finalidade: Optional[str] = None
    tipo_material: Optional[str] = None
    classe: Optional[str] = None
    subclasses: Optional[str] = None
    unidade_medida: Optional[str] = None
    demanda_mensal: Optional[int] = Field(None, ge=0)
    imagem_url: Optional[str] = None
    status: Optional[bool] = None


class ProdutoResponse(ProdutoBase):
    id: int
    criado_em: datetime
    atualizado_em: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


class ProdutoListResponse(BaseModel):
    items: list[ProdutoResponse]
    total: int
    page: int
    page_size: int
    total_pages: int

