from sqlalchemy.orm import Session
from datetime import timedelta
from typing import Optional
from app.repository.usuario_repository import UsuarioRepository
from app.core.security import verify_password, get_password_hash, create_access_token
from app.core.config import settings
from app.schemas.usuario import LoginRequest, TokenResponse


class AuthService:
    def __init__(self, db: Session):
        self.repository = UsuarioRepository(db)
        self.db = db

    def authenticate_user(self, login_data: LoginRequest) -> Optional[dict]:
        usuario = self.repository.get_by_username(login_data.username)
        
        if not usuario:
            return None
        
        if not verify_password(login_data.password, usuario.hashed_password):
            return None
        
        if not usuario.is_active:
            return None

        return {
            "id": usuario.id,
            "username": usuario.username,
            "email": usuario.email,
            "is_admin": usuario.is_admin,
        }

    def create_token(self, user_data: dict) -> TokenResponse:
        expires_delta = timedelta(minutes=settings.JWT_EXPIRES)
        access_token = create_access_token(
            data={"sub": user_data["username"], "user_id": user_data["id"]},
            expires_delta=expires_delta,
        )
        
        return TokenResponse(
            access_token=access_token,
            token_type="bearer",
            expires_in=settings.JWT_EXPIRES * 60,
        )

    def get_user_by_username(self, username: str) -> Optional[dict]:
        usuario = self.repository.get_by_username(username)
        if not usuario:
            return None
        return {
            "id": usuario.id,
            "username": usuario.username,
            "email": usuario.email,
            "is_admin": usuario.is_admin,
            "is_active": usuario.is_active,
        }

