import os
from pathlib import Path

os.environ.setdefault("NEXUS_API_TOKEN", "test-api-token")
os.environ.setdefault("NEXUS_OWNER_TOKEN", "test-owner-token")
os.environ.setdefault("NEXUS_DATABASE_PATH", "./.test-data/nexus-test.db")

from fastapi.testclient import TestClient
from nexus_sky.main import app

client = TestClient(app)
API = {"Authorization": "Bearer test-api-token"}
OWNER = {"Authorization": "Bearer test-owner-token"}


def test_health_is_public_and_execution_disabled():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["execution_enabled"] is False


def test_agents_require_authentication():
    assert client.get("/api/v1/agents").status_code == 401
    assert client.get("/api/v1/agents", headers=API).status_code == 200


def test_task_is_queued_not_executed():
    response = client.post("/api/v1/tasks", headers=API, json={"title": "Test task"})
    assert response.status_code == 201
    assert response.json()["state"] == "queued"
    assert response.json()["execution_started"] is False


def test_approval_requires_owner_and_never_executes():
    created = client.post("/api/v1/approvals", headers=API, json={"action": "publish", "target": "demo", "reason": "test"})
    assert created.status_code == 201
    approval_id = created.json()["id"]
    denied = client.post(f"/api/v1/approvals/{approval_id}/decision", headers=API, json={"decision": "approved"})
    assert denied.status_code == 401
    approved = client.post(f"/api/v1/approvals/{approval_id}/decision", headers=OWNER, json={"decision": "approved"})
    assert approved.status_code == 200
    assert approved.json()["execution_started"] is False
