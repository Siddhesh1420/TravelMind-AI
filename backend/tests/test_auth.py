from fastapi.testclient import TestClient
from main import app, limiter
import pytest

client = TestClient(app)

def get_token(username):
    client.post("/register", data={"username": username, "password": "password123"})
    r = client.post("/token", data={"username": username, "password": "password123"})
    return r.json()["access_token"]

@pytest.fixture(autouse=True)
def no_rate_limit():
    limiter.enabled = False
    yield
    limiter.enabled = True


def test_register_then_login_returns_token():
    # 1. register a user
    r = client.post("/register", data={"username": "alice", "password": "password123"})
    assert r.status_code == 200

    # 2. log in with the same credentials
    r = client.post("/token", data={"username": "alice", "password": "password123"})
    assert r.status_code == 200
    assert "access_token" in r.json()
    
def test_login_wrong_password_rejected():
    client.post("/register", data={"username": "bob", "password": "password123"})
    r = client.post("/token", data={"username": "bob", "password": "wrongpass"})
    assert r.status_code == 401


def test_register_short_password_rejected():
    r = client.post("/register", data={"username": "carol", "password": "short"})
    assert r.status_code == 400


def test_register_duplicate_username_rejected():
    client.post("/register", data={"username": "dave", "password": "password123"})
    r = client.post("/register", data={"username": "dave", "password": "password123"})
    assert r.status_code == 400

def test_me_without_token_returns_401():
    r = client.get("/me")
    assert r.status_code == 401


def test_me_with_token_returns_username():
    client.post("/register", data={"username": "erin", "password": "password123"})
    token = client.post("/token", data={"username": "erin", "password": "password123"}).json()["access_token"]
    r = client.get("/me", headers={"Authorization": f"Bearer {token}"})
    assert r.status_code == 200
    assert r.json()["username"] == "erin"

def test_history_without_token_returns_401():
    r = client.get("/trips/history")
    assert r.status_code == 401


def test_history_empty_for_new_user():
    token = get_token("frank")
    r = client.get("/trips/history", headers={"Authorization": f"Bearer {token}"})
    assert r.status_code == 200
    assert r.json()["total"] == 0


def test_history_bad_index_returns_404():
    token = get_token("gina")
    r = client.get("/trips/history/-1", headers={"Authorization": f"Bearer {token}"})
    assert r.status_code == 404


def test_tampered_token_rejected():
    token = get_token("hank")
    bad = token[:-3] + "abc"
    r = client.get("/me", headers={"Authorization": f"Bearer {bad}"})
    assert r.status_code == 401 