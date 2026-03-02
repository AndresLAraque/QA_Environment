import pytest
from unittest.mock import patch, Mock
from app.client import ApiClient


@pytest.mark.unit
@patch("app.client.requests.get")
def test_get_post_mocked(mock_get):

    fake_response = Mock()
    fake_response.json.return_value = {
        "id": 1,
        "title": "fake title",
        "body": "fake body"
    }
    fake_response.raise_for_status.return_value = None

    mock_get.return_value = fake_response

    client = ApiClient("https://fakeapi.com")
    result = client.get_post(1)

    assert result["id"] == 1
    assert result["title"] == "fake title"