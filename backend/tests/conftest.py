import os
import sys
import tempfile
from pathlib import Path

import app.entities.comments.model  # noqa: F401
import app.entities.items.model  # noqa: F401
import app.entities.likes.model  # noqa: F401
import app.entities.photos.model  # noqa: F401

# IMPORTS EXPLÍCITOS DOS MODELS (garante que Base.metadata conheça todas as tabelas)
# Ajuste aqui caso adicione novas entidades no futuro
# Esses imports registram os modelos no MetaData do SQLAlchemy antes do create_all()
import app.entities.users.model  # noqa: F401
import pytest
from app.db import Base
from app.main import app
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# --- garante que 'backend' esteja no sys.path independentemente do CWD ---
backend_dir = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(backend_dir))
# ----------------------------------------------------------------------


# cria um sqlite temporário para toda a sessão de testes
@pytest.fixture(scope="session")
def tmp_sqlite_file():
    fd, path = tempfile.mkstemp(prefix="test_petamigo_", suffix=".db")
    os.close(fd)
    yield path
    try:
        os.remove(path)
    except Exception:
        pass


@pytest.fixture(scope="session")
def test_engine(tmp_sqlite_file):
    url = f"sqlite:///{tmp_sqlite_file}"
    engine = create_engine(url, connect_args={"check_same_thread": False})
    yield engine
    engine.dispose()


@pytest.fixture(scope="session")
def TestSessionLocal(test_engine):
    return sessionmaker(autocommit=False, autoflush=False, bind=test_engine)


@pytest.fixture(scope="session", autouse=True)
def prepare_database(test_engine):
    # cria schema no engine de teste (todas as tabelas já foram importadas acima)
    Base.metadata.create_all(bind=test_engine)
    yield
    Base.metadata.drop_all(bind=test_engine)


@pytest.fixture()
def db_session(TestSessionLocal):
    session = TestSessionLocal()
    try:
        yield session
    finally:
        session.rollback()
        session.close()


@pytest.fixture()
def client(db_session, monkeypatch):
    # Override da dependência get_db para devolver a sessão de teste
    def _get_test_db():
        try:
            yield db_session
        finally:
            pass

    # monkeypatch por caminho de import usado na app
    monkeypatch.setattr("app.db.get_db", _get_test_db)
    client = TestClient(app)
    yield client


@pytest.fixture()
def auth_client(client):
    # registra e loga um usuário, retorna client com header Authorization
    reg = client.post(
        "/api/users/register",
        json={
            "name": "testuser",
            "email": "testuser@example.com",
            "password": "secretpw",
        },
    )
    if reg.status_code not in (200, 201):
        try:
            print("\n--- DEBUG register ---\n", reg.json())
        except Exception:
            print("\n--- DEBUG register text ---\n", reg.text)
    assert reg.status_code in (200, 201)

    login = client.post(
        "/api/users/login",
        json={"email": "testuser@example.com", "password": "secretpw"},
    )
    if login.status_code != 200:
        try:
            print("\n--- DEBUG login ---\n", login.json())
        except Exception:
            print("\n--- DEBUG login text ---\n", login.text)
    assert login.status_code == 200
    token = login.json().get("access_token")
    assert token
    client.headers.update({"Authorization": f"Bearer {token}"})
    return client


@pytest.fixture()
def seed_items(db_session):
    from app.entities.items.model import Item

    items = []
    for i in range(3):
        it = Item(title=f"Pet {i+1}", description="desc", type="pet")
        db_session.add(it)
        items.append(it)
    db_session.commit()
    return items
