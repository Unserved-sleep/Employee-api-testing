def test_create_employee(
        api_context,
        auth_token
):

    response = api_context.post(
        "/employees/",
        headers={
            "Authorization": f"Bearer {auth_token}"
        },
        data={
            "name": "John",
            "department": "IT",
            "designation": "Developer"
        }
    )

    assert response.status == 200

    body = response.json()

    assert body["name"] == "John"
    assert body["department"] == "IT"


def test_get_employees(
        api_context,
        auth_token
):

    response = api_context.get(
        "/employees/",
        headers={
            "Authorization": f"Bearer {auth_token}"
        }
    )

    assert response.status == 200


def test_get_employee_by_id(
        api_context,
        auth_token
):

    response = api_context.get(
        "/employees/1",
        headers={
            "Authorization": f"Bearer {auth_token}"
        }
    )

    assert response.status == 200