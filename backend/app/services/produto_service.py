from sqlalchemy.orm import Session
from typing import Optional
from fastapi import UploadFile
import os
import uuid
from pathlib import Path
from app.repository.produto_repository import ProdutoRepository
from app.schemas.produto import ProdutoCreate, ProdutoUpdate, ProdutoListResponse
from app.core.config import settings


class ProdutoService:
    def __init__(self, db: Session):
        self.repository = ProdutoRepository(db)
        self.db = db

    def create_produto(self, produto_data: ProdutoCreate) -> dict:
        produto_dict = produto_data.model_dump()
        produto = self.repository.create(produto_dict)
        return produto

    def get_produto(self, produto_id: int) -> Optional[dict]:
        produto = self.repository.get_by_id(produto_id)
        if not produto:
            return None
        return produto

    def list_produtos(
        self,
        page: int = 1,
        page_size: int = 10,
        nome: Optional[str] = None,
        filial: Optional[str] = None,
        classe: Optional[str] = None,
        status: Optional[bool] = None,
    ) -> ProdutoListResponse:
        skip = (page - 1) * page_size
        produtos, total = self.repository.get_all(
            skip=skip,
            limit=page_size,
            nome=nome,
            filial=filial,
            classe=classe,
            status=status,
        )

        total_pages = (total + page_size - 1) // page_size

        return ProdutoListResponse(
            items=produtos,
            total=total,
            page=page,
            page_size=page_size,
            total_pages=total_pages,
        )

    def update_produto(self, produto_id: int, produto_data: ProdutoUpdate) -> Optional[dict]:
        produto = self.repository.get_by_id(produto_id)
        if not produto:
            return None

        update_data = produto_data.model_dump(exclude_unset=True)
        produto = self.repository.update(produto, update_data)
        return produto

    def delete_produto(self, produto_id: int) -> bool:
        produto = self.repository.get_by_id(produto_id)
        if not produto:
            return False
        self.repository.delete(produto)
        return True

    def upload_imagem(self, file: UploadFile) -> str:
        # Validar tipo de arquivo
        allowed_extensions = {".jpg", ".jpeg", ".png", ".gif", ".webp"}
        file_ext = Path(file.filename).suffix.lower()
        
        if file_ext not in allowed_extensions:
            raise ValueError("Tipo de arquivo não permitido")

        # Validar tamanho
        contents = file.file.read()
        if len(contents) > settings.MAX_UPLOAD_SIZE:
            raise ValueError("Arquivo muito grande")

        # Gerar nome único
        filename = f"{uuid.uuid4()}{file_ext}"
        filepath = Path(settings.UPLOAD_DIR) / filename

        # Salvar arquivo
        os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
        with open(filepath, "wb") as f:
            f.write(contents)

        # Retornar URL relativa
        return f"/uploads/{filename}"

