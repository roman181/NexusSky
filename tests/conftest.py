import os

os.environ.setdefault("NEXUS_API_TOKEN", "test-api-token")
os.environ.setdefault("NEXUS_OWNER_TOKEN", "test-owner-token")
os.environ.setdefault("NEXUS_DATABASE_PATH", "./.test-data/nexus-test.db")


def pytest_configure():
    # Keep async router tests deterministic and avoid requiring Trio.
    pass


import pytest

@pytest.fixture
def anyio_backend():
    return "asyncio"
