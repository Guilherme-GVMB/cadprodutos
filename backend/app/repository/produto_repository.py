from sqlalchemy.orm import Session
from sqlalchemy import or_, and_
from typing import Optional, List, Tuple
from app.models.produto import Produto


class ProdutoRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, produto_data: dict) -> Produto:
        produto = Produto(**produto_data)
        self.db.add(produto)
        self.db.commit()
        self.db.refresh(produto)
        return produto

    def get_by_id(self, produto_id: int) -> Optional[Produto]:
        return self.db.query(Produto).filter(Produto.id == produto_id).first()

    def get_all(
        self,
        skip: int = 0,
        limit: int = 10,
        nome: Optional[str] = None,
        filial: Optional[str] = None,
        classe: Optional[str] = None,
        status: Optional[bool] = None,
    ) -> Tuple[List[Produto], int]:
        query = self.db.query(Produto)

        if nome:
            query = query.filter(Produto.nome.ilike(f"%{nome}%"))

        if filial:
            query = query.filter(Produto.filial == filial)

        if classe:
            query = query.filter(Produto.classe == classe)

        if status is not None:
            query = query.filter(Produto.status == status)

        total = query.count()
        produtos = query.offset(skip).limit(limit).all()

        return produtos, total

    def update(self, produto: Produto, produto_data: dict) -> Produto:
        for key, value in produto_data.items():
            if value is not None:
                setattr(produto, key, value)
        
        self.db.commit()
        self.db.refresh(produto)
        return produto

    def delete(self, produto: Produto) -> None:
        produto.status = False
        self.db.commit()

    def hard_delete(self, produto: Produto) -> None:
        self.db.delete(produto)
        self.db.commit()

