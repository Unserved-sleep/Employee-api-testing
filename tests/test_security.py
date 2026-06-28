def test_no_token(api_context):

    response = api_context.get("/employees/")

    assert response.status == 401


def test_invalid_token(api_context):

    response = api_context.get(
        "/employees/",
        headers={
            "Authorization": "Bearer abc123"
        }
    )

    assert response.status == 401


def test_modified_token(
        api_context,
        auth_token
):

    bad_token = auth_token + "xyz"

    response = api_context.get(
        "/employees/",
        headers={
            "Authorization": f"Bearer {bad_token}"
        }
    )

    assert response.status == 401