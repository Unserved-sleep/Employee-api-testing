import pytest

@pytest.fixture(scope="session")
def api_context(playwright):
    context = playwright.request.new_context(
        base_url="http://127.0.0.1:8000"
    )

    yield context

    context.dispose()


@pytest.fixture(scope="session")
def auth_token(api_context):

    response = api_context.post(
        "/login",
        data={
            "email": "aditya@test.com",
            "password": "password123"
        }
    )

    assert response.status == 200

    return response.json()["access_token"]