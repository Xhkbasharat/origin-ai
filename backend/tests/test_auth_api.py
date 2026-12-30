
import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app import models
from app.database import Base, get_db
from app.main import app


# Independent in-memory test database
TEST_ENGINE = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

TestingSessionLocal = sessionmaker(
    bind=TEST_ENGINE,
    autoflush=False,
    autocommit=False,
    expire_on_commit=False,
)


@pytest.fixture()
def client():

    Base.metadata.create_all(bind=TEST_ENGINE)

    def override_get_db():
        db = TestingSessionLocal()

        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=TEST_ENGINE)


def test_health_endpoint(client):

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_register_user(client):

    response = client.post(
        "/api/v1/auth/register",
        json={
            "username": "archaeologist",
            "email": "researcher@example.com",
            "password": "StrongPassword123",
            "full_name": "Test Researcher",
        },
    )

    assert response.status_code == 201
    assert response.json()["username"] == "archaeologist"


def test_login_user(client):

    client.post(
        "/api/v1/auth/register",
        json={
            "username": "researcher2",
            "email": "researcher2@example.com",
            "password": "StrongPassword123",
        },
    )

    response = client.post(
        "/api/v1/auth/login",
        data={
            "username": "researcher2@example.com",
            "password": "StrongPassword123",
        },
    )

    assert response.status_code == 200
    assert "access_token" in response.json()


def test_authenticated_user_profile(client):

    client.post(
        "/api/v1/auth/register",
        json={
            "username": "researcher3",
            "email": "researcher3@example.com",
            "password": "StrongPassword123",
        },
    )

    login = client.post(
        "/api/v1/auth/login",
        data={
            "username": "researcher3@example.com",
            "password": "StrongPassword123",
        },
    )

    token = login.json()["access_token"]

    response = client.get(
        "/api/v1/auth/me",
        headers={
            "Authorization": f"Bearer {token}"
        },
    )

    assert response.status_code == 200
    assert response.json()["username"] == "researcher3"


def test_profile_without_token(client):

    response = client.get("/api/v1/auth/me")

    assert response.status_code == 401
