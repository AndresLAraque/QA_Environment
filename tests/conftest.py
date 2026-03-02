import pytest
from app.client import ApiClient

@pytest.fixture
def api_client():
    return ApiClient("https://jsonplaceholder.typicode.com")