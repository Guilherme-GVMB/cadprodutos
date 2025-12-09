"""
Script para criar usuário administrador inicial
"""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from sqlalchemy.orm import Session
from app.db.database import SessionLocal
from app.repository.usuario_repository import UsuarioRepository
from app.core.security import get_password_hash


def create_admin_user():
    db: Session = SessionLocal()
    try:
        repo = UsuarioRepository(db)
        
        # Verificar se já existe admin
        admin = repo.get_by_username("admin")
        if admin:
            print("Usuário admin já existe!")
            return
        
        # Criar admin
        admin_data = {
            "username": "admin",
            "email": "admin@example.com",
            "hashed_password": get_password_hash("admin123"),
            "nome_completo": "Administrador",
            "is_active": True,
            "is_admin": True,
        }
        
        repo.create(admin_data)
        print("Usuário admin criado com sucesso!")
        print("Username: admin")
        print("Password: admin123")
        
    except Exception as e:
        print(f"Erro ao criar admin: {e}")
    finally:
        db.close()


if __name__ == "__main__":
    create_admin_user()

