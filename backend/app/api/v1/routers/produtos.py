from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.orm import Session
from typing import Optional
from app.db.database import get_db
from app.services.produto_service import ProdutoService
from app.schemas.produto import ProdutoCreate, ProdutoUpdate, ProdutoResponse, ProdutoListResponse
from app.auth.dependencies import get_current_user

router = APIRouter()


@router.post("/", response_model=ProdutoResponse, status_code=status.HTTP_201_CREATED)
async def criar_produto(
    produto_data: ProdutoCreate,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    service = ProdutoService(db)
    produto = service.create_produto(produto_data)
    return produto


@router.get("/", response_model=ProdutoListResponse)
async def listar_produtos(
    page: int = 1,
    page_size: int = 10,
    nome: Optional[str] = None,
    filial: Optional[str] = None,
    classe: Optional[str] = None,
    status: Optional[bool] = None,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    service = ProdutoService(db)
    result = service.list_produtos(
        page=page,
        page_size=page_size,
        nome=nome,
        filial=filial,
        classe=classe,
        status=status,
    )
    return result


@router.get("/{produto_id}", response_model=ProdutoResponse)
async def obter_produto(
    produto_id: int,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    service = ProdutoService(db)
    produto = service.get_produto(produto_id)
    
    if not produto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Produto não encontrado",
        )
    
    return produto


@router.put("/{produto_id}", response_model=ProdutoResponse)
async def atualizar_produto(
    produto_id: int,
    produto_data: ProdutoUpdate,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    service = ProdutoService(db)
    produto = service.update_produto(produto_id, produto_data)
    
    if not produto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Produto não encontrado",
        )
    
    return produto


@router.patch("/{produto_id}", response_model=ProdutoResponse)
async def atualizar_produto_parcial(
    produto_id: int,
    produto_data: ProdutoUpdate,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    service = ProdutoService(db)
    produto = service.update_produto(produto_id, produto_data)
    
    if not produto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Produto não encontrado",
        )
    
    return produto


@router.delete("/{produto_id}", status_code=status.HTTP_204_NO_CONTENT)
async def deletar_produto(
    produto_id: int,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    service = ProdutoService(db)
    success = service.delete_produto(produto_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Produto não encontrado",
        )
    
    return None


@router.post("/upload", status_code=status.HTTP_200_OK)
async def upload_imagem(
    file: UploadFile = File(...),
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    service = ProdutoService(db)
    try:
        imagem_url = service.upload_imagem(file)
        return {"imagem_url": imagem_url}
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )

