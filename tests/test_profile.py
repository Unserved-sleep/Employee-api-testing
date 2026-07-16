def test_profile(api_context):

    login_response = api_context.post(
        "/login",
        data={
            "email": "aditya@test.com",
            "password": "password123"
        }
    )

    token = login_response.json()["access_token"]

    response = api_context.get(
        "/profile",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status == 200

    body = response.json()

    assert body["email"] == "aditya@test.com"