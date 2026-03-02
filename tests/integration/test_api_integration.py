import pytest
from app.client import ApiClient


@pytest.mark.integration
def test_get_post_real():
    client = ApiClient("https://jsonplaceholder.typicode.com")
    result = client.get_post(1)

    assert result["id"] == 1