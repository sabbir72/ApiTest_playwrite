import pytest  # type: ignore[import]
from utils.api_client import APIClient

@pytest.fixture(scope="session")
def api():
    client = APIClient()
    yield client
    client.close()