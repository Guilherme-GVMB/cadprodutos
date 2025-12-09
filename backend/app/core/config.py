from pydantic_settings import BaseSettings
from typing import List
import json
import os


class Settings(BaseSettings):
    # Database
    DATABASE_URL: str = "postgresql+psycopg2://postgres:postgres@db:5432/produtosdb"
    
    # JWT
    JWT_SECRET: str = "trocar_depois_por_uma_chave_secreta_muito_segura"
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRES: int = 30  # minutos
    
    # CORS
    CORS_ORIGINS: List[str] = ["http://localhost:5173", "http://localhost:3000"]
    
    # Upload
    UPLOAD_DIR: str = "uploads"
    MAX_UPLOAD_SIZE: int = 5 * 1024 * 1024  # 5MB
    
    class Config:
        env_file = ".env"
        case_sensitive = True
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Se CORS_ORIGINS vier como string JSON do docker-compose, converter
        if isinstance(self.CORS_ORIGINS, str):
            try:
                self.CORS_ORIGINS = json.loads(self.CORS_ORIGINS)
            except:
                self.CORS_ORIGINS = [self.CORS_ORIGINS]


settings = Settings()

