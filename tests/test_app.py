import os
import sys
import importlib
import pytest

# === adăugăm root-ul proiectului în sys.path ===
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(CURRENT_DIR)
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)


@pytest.fixture
def client():
    app_module = importlib.import_module("app")
    app = app_module.create_app()
    app.testing = True
    with app.test_client() as client:
        yield client


def test_index(client):
    resp = client.get("/")
    assert resp.status_code == 200
    assert b"Hello" in resp.data


def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["status"] == "ok"


def test_api_hello_default(client):
    resp = client.get("/api/hello")
    assert resp.status_code == 200
    data = resp.get_json()
    assert "Hello, world" in data["message"]


def test_api_hello_with_name(client):
    resp = client.get("/api/hello?name=Vlada")
    assert resp.status_code == 200
    data = resp.get_json()
    assert "Vlada" in data["message"]
