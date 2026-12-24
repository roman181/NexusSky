import os
import pytest
from fastapi.testclient import TestClient

os.environ.setdefault("NEXUS_API_TOKEN", "test-api-token")
os.environ.setdefault("NEXUS_OWNER_TOKEN", "test-owner-token")
os.environ.setdefault("NEXUS_DATABASE_PATH", "./.test-data/nexus-test.db")

from nexus_sky.main import app


@pytest.fixture
def anyio_backend():
    return "asyncio"


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client
