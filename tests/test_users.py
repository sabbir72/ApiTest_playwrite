def test_get_users(api):

    response = api.request.get("/api/users?page=2")

    assert response.status == 200

    body = response.json()

    assert body["page"] == 2

    assert len(body["data"]) > 0