import os
import pytest

os.environ.setdefault("NEXUS_API_TOKEN", "test-api-token")
os.environ.setdefault("NEXUS_OWNER_TOKEN", "test-owner-token")
os.environ.setdefault("NEXUS_DATABASE_PATH", "./.test-data/nexus-test.db")

from fastapi.testclient import TestClient
from nexus_sky.main import app

API = {"Authorization": "Bearer test-api-token"}
OWNER = {"Authorization": "Bearer test-owner-token"}


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as test_client:
        yield test_client


def test_health_is_public_and_execution_disabled(client):
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["execution_enabled"] is False


def test_agents_require_authentication(client):
    assert client.get("/api/v1/agents").status_code == 401
    assert client.get("/api/v1/agents", headers=API).status_code == 200


def test_task_is_queued_not_executed(client):
    response = client.post("/api/v1/tasks", headers=API, json={"title": "Test task"})
    assert response.status_code == 201
    assert response.json()["state"] == "queued"
    assert response.json()["execution_started"] is False


def test_approval_requires_owner_and_never_executes(client):
    created = client.post("/api/v1/approvals", headers=API, json={"action": "publish", "target": "demo", "reason": "test"})
    assert created.status_code == 201
    approval_id = created.json()["id"]
    denied = client.post(f"/api/v1/approvals/{approval_id}/decision", headers=API, json={"decision": "approved"})
    assert denied.status_code == 401
    approved = client.post(f"/api/v1/approvals/{approval_id}/decision", headers=OWNER, json={"decision": "approved"})
    assert approved.status_code == 200
    assert approved.json()["execution_started"] is False
