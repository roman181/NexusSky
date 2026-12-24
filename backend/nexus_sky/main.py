from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from . import __version__
from .config import settings
from .db import audit, connect, initialize
from .security import require_api_token, require_owner_token
from .ai.router import route_chat
from .ai.schemas import ChatRequest
from .ai.providers import ProviderError

app = FastAPI(title=settings.app_name, version=__version__, description="Controlled-autonomy AI office control plane. Task requests are recorded, never executed by this MVP.")
app.add_middleware(CORSMiddleware, allow_origins=settings.allowed_origins, allow_credentials=False, allow_methods=["GET", "POST"], allow_headers=["Authorization", "Content-Type"])


@app.on_event("startup")
def startup() -> None:
    initialize()


def now() -> str:
    return datetime.now(timezone.utc).isoformat()


class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: str = Field(default="", max_length=10000)
    requested_by: str = Field(default="owner", min_length=1, max_length=80)


class ApprovalCreate(BaseModel):
    action: str = Field(min_length=1, max_length=100)
    target: str = Field(min_length=1, max_length=500)
    reason: str = Field(min_length=1, max_length=2000)


class ApprovalDecision(BaseModel):
    decision: str = Field(pattern="^(approved|denied)$")
    reason: str = Field(default="", max_length=1000)


@app.get("/api/v1/health")
def health():
    return {"status": "online", "version": __version__, "runtime": "control-plane-only", "execution_enabled": False, "checked_at": now()}


@app.post("/api/v1/ai/chat", dependencies=[Depends(require_api_token)])
async def ai_chat(payload: ChatRequest):
    try:
        return await route_chat(payload)
    except ProviderError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc


@app.get("/api/v1/ai/providers", dependencies=[Depends(require_api_token)])
def ai_providers():
    return {
        "local": {"provider": "ollama", "configured": bool(settings.ollama_base_url and settings.local_model), "base_url": settings.ollama_base_url, "model": settings.local_model},
        "cloud": {"provider": "openai-compatible", "configured": bool(settings.cloud_base_url and settings.cloud_model and settings.cloud_api_key), "base_url": settings.cloud_base_url, "model": settings.cloud_model, "api_key_present": bool(settings.cloud_api_key)},
        "privacy": {"private_data_cloud_allowed": False, "cloud_requires_explicit_opt_in": True},
    }


@app.get("/api/v1/agents", dependencies=[Depends(require_api_token)])
def agents():
    return {"items": [
        {"id": "director", "name": "NEXUS Director", "role": "coordination", "status": "ready", "execution_enabled": False},
        {"id": "developer", "name": "Forge", "role": "development", "status": "ready", "execution_enabled": False},
        {"id": "researcher", "name": "Scout", "role": "research", "status": "ready", "execution_enabled": False},
        {"id": "security", "name": "Sentinel", "role": "security", "status": "ready", "execution_enabled": False},
        {"id": "qa", "name": "Verifier", "role": "quality_assurance", "status": "ready", "execution_enabled": False},
    ]}


@app.post("/api/v1/tasks", status_code=201, dependencies=[Depends(require_api_token)])
def create_task(payload: TaskCreate):
    task_id, created = str(uuid4()), now()
    with connect() as conn:
        conn.execute("INSERT INTO tasks(id,title,description,state,created_at,requested_by) VALUES(?,?,?,?,?,?)", (task_id, payload.title, payload.description, "queued", created, payload.requested_by))
    audit("task.created", payload.requested_by, task_id, {"title": payload.title, "state": "queued"}, created)
    return {"id": task_id, "title": payload.title, "description": payload.description, "state": "queued", "created_at": created, "execution_started": False}


@app.get("/api/v1/tasks", dependencies=[Depends(require_api_token)])
def list_tasks():
    with connect() as conn:
        rows = conn.execute("SELECT id,title,description,state,created_at,requested_by FROM tasks ORDER BY created_at DESC LIMIT 200").fetchall()
    return {"items": [dict(row) for row in rows]}


@app.post("/api/v1/approvals", status_code=201, dependencies=[Depends(require_api_token)])
def create_approval(payload: ApprovalCreate):
    approval_id, created = str(uuid4()), now()
    with connect() as conn:
        conn.execute("INSERT INTO approvals(id,action,target,reason,status,created_at) VALUES(?,?,?,?,?,?)", (approval_id, payload.action, payload.target, payload.reason, "pending", created))
    audit("approval.requested", "agent_or_user", approval_id, payload.model_dump(), created)
    return {"id": approval_id, "action": payload.action, "target": payload.target, "reason": payload.reason, "status": "pending", "created_at": created}


@app.get("/api/v1/approvals", dependencies=[Depends(require_api_token)])
def list_approvals():
    with connect() as conn:
        rows = conn.execute("SELECT id,action,target,reason,status,created_at,decided_at,decided_by FROM approvals ORDER BY created_at DESC LIMIT 200").fetchall()
    return {"items": [dict(row) for row in rows]}


@app.post("/api/v1/approvals/{approval_id}/decision", dependencies=[Depends(require_owner_token)])
def decide_approval(approval_id: str, payload: ApprovalDecision):
    decided = now()
    with connect() as conn:
        row = conn.execute("SELECT status FROM approvals WHERE id=?", (approval_id,)).fetchone()
        if row is None:
            raise HTTPException(status_code=404, detail="Approval not found")
        if row["status"] != "pending":
            raise HTTPException(status_code=409, detail="Approval is no longer pending")
        conn.execute("UPDATE approvals SET status=?, decided_at=?, decided_by='owner' WHERE id=?", (payload.decision, decided, approval_id))
    audit("approval.decided", "owner", approval_id, {"decision": payload.decision, "reason": payload.reason}, decided)
    return {"id": approval_id, "status": payload.decision, "decided_at": decided, "execution_started": False}


@app.get("/api/v1/audit", dependencies=[Depends(require_api_token)])
def audit_events():
    with connect() as conn:
        rows = conn.execute("SELECT id,event_type,actor,target,details_json,created_at FROM audit_events ORDER BY id DESC LIMIT 500").fetchall()
    return {"items": [dict(row) for row in rows]}
