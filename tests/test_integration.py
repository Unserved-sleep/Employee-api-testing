def test_login_create_employee(
        api_context,
        auth_token
):

    response = api_context.post(
        "/employees/",
        headers={
            "Authorization": f"Bearer {auth_token}"
        },
        data={
            "name": "Mike",
            "department": "QA",
            "designation": "Tester"
        }
    )

    assert response.status == 200