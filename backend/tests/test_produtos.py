import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.db.database import Base, get_db
from app.core.security import get_password_hash
from app.models.usuario import Usuario

# Banco de dados de teste em memória
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="function")
def db():
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    
    # Criar usuário de teste
    test_user = Usuario(
        username="testuser",
        email="test@test.com",
        hashed_password=get_password_hash("testpass"),
        is_active=True,
        is_admin=False
    )
    db.add(test_user)
    db.commit()
    
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="function")
def client(db):
    def override_get_db():
        try:
            yield db
        finally:
            pass
    
    app.dependency_overrides[get_db] = override_get_db
    client = TestClient(app)
    return client


@pytest.fixture
def auth_token(client):
    response = client.post(
        "/api/v1/auth/login",
        json={"username": "testuser", "password": "testpass"}
    )
    return response.json()["access_token"]


def test_login(client):
    response = client.post(
        "/api/v1/auth/login",
        json={"username": "testuser", "password": "testpass"}
    )
    assert response.status_code == 200
    assert "access_token" in response.json()


def test_create_produto(client, auth_token):
    produto_data = {
        "nome": "Produto Teste",
        "filial": "Filial 1",
        "demanda_mensal": 100,
        "status": True
    }
    response = client.post(
        "/api/v1/produtos",
        json=produto_data,
        headers={"Authorization": f"Bearer {auth_token}"}
    )
    assert response.status_code == 201
    assert response.json()["nome"] == "Produto Teste"


def test_list_produtos(client, auth_token):
    response = client.get(
        "/api/v1/produtos",
        headers={"Authorization": f"Bearer {auth_token}"}
    )
    assert response.status_code == 200
    assert "items" in response.json()

