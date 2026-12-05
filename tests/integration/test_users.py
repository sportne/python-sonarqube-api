import secrets
import uuid


def test_user_lifecycle(sonarqube_client):
    users = sonarqube_client.users_v2
    login = "integration-" + uuid.uuid4().hex
    created = users.create_user(
        login=login,
        name="Integration Test User",
        password=secrets.token_urlsafe(24) + "aA1!",
    )
    created.raise_for_status()
    user_id = created.json()["id"]
    try:
        response = users.search_users(q=login, active=True)
        response.raise_for_status()
        assert user_id in {user["id"] for user in response.json()["users"]}
    finally:
        users.deactivate_user(user_id=user_id).raise_for_status()

    response = users.search_users(q=login, active=False)
    response.raise_for_status()
    assert user_id in {user["id"] for user in response.json()["users"]}
