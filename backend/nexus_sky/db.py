import json
import sqlite3
from pathlib import Path
from typing import Any

from .config import settings


def connect() -> sqlite3.Connection:
    path = Path(settings.database_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    return conn


def initialize() -> None:
    with connect() as conn:
        conn.executescript("""
        PRAGMA journal_mode=WAL;
        CREATE TABLE IF NOT EXISTS tasks (
            id TEXT PRIMARY KEY, title TEXT NOT NULL, description TEXT NOT NULL,
            state TEXT NOT NULL, created_at TEXT NOT NULL, requested_by TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS audit_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT, event_type TEXT NOT NULL,
            actor TEXT NOT NULL, target TEXT NOT NULL, details_json TEXT NOT NULL,
            created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS approvals (
            id TEXT PRIMARY KEY, action TEXT NOT NULL, target TEXT NOT NULL,
            reason TEXT NOT NULL, status TEXT NOT NULL, created_at TEXT NOT NULL,
            decided_at TEXT, decided_by TEXT
        );
        """)


def audit(event_type: str, actor: str, target: str, details: dict[str, Any], created_at: str) -> None:
    with connect() as conn:
        conn.execute(
            "INSERT INTO audit_events(event_type, actor, target, details_json, created_at) VALUES (?, ?, ?, ?, ?)",
            (event_type, actor, target, json.dumps(details, ensure_ascii=False), created_at),
        )
