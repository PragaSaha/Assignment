import pytest
from app.main import app

@pytest.fixture
def client():
    app.testing = True
    return app.test_client()

def test_register_missing_fields(client):
    res = client.post("/register", data={})
    assert res.status_code == 400

def test_register_success(client, monkeypatch):
    # Mock Firestore and Celery for unit test
    monkeypatch.setattr("app.main.db.collection", lambda name: FakeCollection())
    monkeypatch.setattr("app.tasks.send_welcome_email.delay", lambda e, f: None)

    res = client.post("/register", data={"email":"a@b.com","fullName":"Alice","password":"secret"})
    assert res.status_code == 200
    assert b"Registration successful" in res.data
