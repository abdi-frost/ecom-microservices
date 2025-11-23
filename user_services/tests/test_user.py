# tests/conftest.py
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from app.db.base import Base
from app.main import app
from app.db.deps import get_db
import uuid
from fastapi.testclient import TestClient

# In-memory SQLite DB
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create tables in test DB
Base.metadata.create_all(bind=engine)

# Dependency override
def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture
def client_fixture():
    Base.metadata.create_all(bind=engine)
    yield TestClient(app)
    Base.metadata.drop_all(bind=engine)



def test_get_users_empty(client_fixture: TestClient):
    response = client_fixture.get("/users/")
    assert response.status_code == 200
    json_data = response.json()
    assert json_data["success"] is True
    assert isinstance(json_data["data"], list)


def test_create_user(client_fixture: TestClient):
    payload = {
        "email": f"{uuid.uuid4()}@example.com",
        "password": "strongpassword",
        "role": "user"
    }
    response = client_fixture.post("/users/", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["data"]["email"] == payload["email"]

def test_get_users_non_empty(client_fixture: TestClient):
    # Create a user
    payload = {
        "email": f"{uuid.uuid4()}@example.com",
        "password": "strongpassword",
        "role": "user"
    }
    client_fixture.post("/users/", json=payload)
    response = client_fixture.get("/users/")
    assert response.status_code == 200
    json_data = response.json()
    assert json_data["success"] is True
    assert isinstance(json_data["data"], list)
    assert len(json_data["data"]) >= 1

def test_get_user_by_id(client_fixture: TestClient):
    # Create user
    payload = {"email": f"{uuid.uuid4()}@example.com", "password": "testpass", "role": "user"}
    create_resp = client_fixture.post("/users/", json=payload)
    user_id = create_resp.json()["data"]["id"]
    # Fetch by id
    response = client_fixture.get(f"/users/{user_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["data"]["email"] == payload["email"]
    assert data["data"]["id"] == user_id

def test_get_user_by_email(client_fixture: TestClient):
    # Create user
    payload = {"email": f"{uuid.uuid4()}@example.com", "password": "testpass", "role": "user"}
    create_resp = client_fixture.post("/users/", json=payload)
    user_email = create_resp.json()["data"]["email"]
    # Fetch by email
    response = client_fixture.get(f"/users/email/{user_email}")
    assert response.status_code == 200
    data = response.json()
    assert data["data"]["email"] == user_email

def test_update_user(client_fixture: TestClient):
    # Create user
    payload = {
        "email": f"{uuid.uuid4()}@example.com", 
        "password": "testpass", "role": "user"
    }
    create_resp = client_fixture.post("/users/", json=payload)
    user_id = create_resp.json()["data"]["id"]
    # Update user
    update_payload = {"email": f"{uuid.uuid4()}@example.com"}
    response = client_fixture.put(f"/users/{user_id}", json=update_payload)
    assert response.status_code == 200
    data = response.json()
    assert data["data"]["email"] == update_payload["email"]
    assert data["data"]["id"] == user_id

def test_delete_user(client_fixture: TestClient):
    # Create user
    payload = {"email": f"{uuid.uuid4()}@example.com", "password": "testpass", "role": "user"}
    create_resp = client_fixture.post("/users/", json=payload)
    user_id = create_resp.json()["data"]["id"]
    # Delete user
    response = client_fixture.delete(f"/users/{user_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    # Verify deletion
    get_resp = client_fixture.get(f"/users/{user_id}")
    assert get_resp.status_code == 404

def test_create_user_invalid_email(client_fixture: TestClient):
    payload = {
        "email": "invalidemail",
        "password": "strongpassword",
        "role": "user"
    }
    response = client_fixture.post("/users/", json=payload)
    assert response.status_code == 422  # Unprocessable Entity
    data = response.json()
    assert data["detail"][0]["loc"] == ["body", "email"]
    assert data["detail"][0]["msg"] == "value is not a valid email address: An email address must have an @-sign."

