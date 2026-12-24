import sqlite3
from contextlib import closing

import pytest
from fastapi.testclient import TestClient

from app import analyzer, drafts, main

LEAD = {"name": "Test Demo", "email": "test@example.com", "company": "Sample Co",
        "service": "Booking automation", "budget": 5000,
        "message": "We want to start next week."}

@pytest.fixture
def client(tmp_path, monkeypatch):
    test_db = tmp_path / "test.db"
    with closing(sqlite3.connect(main.DB_PATH)) as real:
        schema = real.execute("SELECT sql FROM sqlite_master WHERE sql IS NOT NULL").fetchall()
    with closing(sqlite3.connect(test_db)) as con, con:
        for (statement,) in schema:
            con.execute(statement)
    monkeypatch.setattr(main, "DB_PATH", test_db)
    monkeypatch.setattr(drafts, "DB_PATH", test_db)
    monkeypatch.setattr(analyzer, "settings", lambda: {"DEMO_MODE": "true"})
    return TestClient(main.app)

def test_save_and_block_duplicate(client):
    assert client.post("/api/leads", json=LEAD).status_code == 201
    assert client.post("/api/leads", json=LEAD).status_code == 409
    assert client.get("/api/leads").json()[0]["category"] == "hot"

def test_reject_bad_input(client):
    bad = {**LEAD, "email": "wrong", "budget": -1}
    assert client.post("/api/leads", json=bad).status_code == 422

def test_change_status(client):
    lead_id = client.post("/api/leads", json=LEAD).json()["id"]
    reply = client.patch(f"/api/leads/{lead_id}", json={"status": "contacted"})
    assert reply.status_code == 200
    assert client.get("/api/leads").json()[0]["status"] == "contacted"

def test_draft_needs_approval(client):
    lead_id = client.post("/api/leads", json=LEAD).json()["id"]
    url = f"/api/leads/{lead_id}/draft"
    draft = client.post(url).json()
    assert draft["approved"] is False
    client.put(url, json={**draft, "approved": True})
    assert client.post(url).json()["approved"] is True

def test_backup_when_gemini_fails(monkeypatch):
    def broken(*args):
        raise TimeoutError
    monkeypatch.setattr(analyzer, "settings", lambda: {"DEMO_MODE": "false"})
    monkeypatch.setattr(analyzer, "ask_gemini", broken)
    result = analyzer.analyse("Chatbot", 5000, "We need it next week.")
    assert result["source"] == "rule-based demo"