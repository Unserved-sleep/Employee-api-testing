def test_login(api_context):

    response = api_context.post(
        "/login",
        data={
            "email": "aditya@test.com",
            "password": "password123"
        }
    )

    assert response.status == 200

    body = response.json()

    assert "access_token" in body