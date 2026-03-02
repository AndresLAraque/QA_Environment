def test_get_post_success(api_client):
    response = api_client.get_post(1)

    assert response["id"] == 1
    assert "title" in response
    assert "body" in response