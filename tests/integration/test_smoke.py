"""Small server compatibility checks independent of scanner provisioning."""

import os
import uuid

import pytest

from sonarqube import SonarQubeClient


@pytest.fixture
def smoke_client():
    return SonarQubeClient(
        os.environ.get("SONARQUBE_TEST_HOST")
        or os.environ.get("SONARQUBE_HOST", "http://localhost:9000"),
        user=os.environ.get("SONARQUBE_USER", "admin"),
        password=os.environ.get("SONARQUBE_PASSWORD", "admin"),
    )


def test_server_authentication(smoke_client):
    response = smoke_client.authentication.validate()
    response.raise_for_status()
    assert response.json()["valid"]


def test_token_authentication_schemes(smoke_client):
    name = "maintenance-" + uuid.uuid4().hex
    response = smoke_client.user_tokens.generate(name=name)
    response.raise_for_status()
    try:
        for scheme in ("bearer", "basic"):
            client = SonarQubeClient(
                smoke_client.host, token=response.json()["token"], token_auth=scheme
            )
            validated = client.authentication.validate()
            validated.raise_for_status()
            assert validated.json()["valid"]
    finally:
        smoke_client.user_tokens.revoke(name=name).raise_for_status()


@pytest.mark.parametrize(
    "provider,create_params,update_params",
    [
        (
            "bitbucket",
            {"url": "http://localhost:9", "personalAccessToken": "test-token"},
            {"url": "http://localhost:9"},
        ),
        (
            "bitbucketcloud",
            {
                "workspace": "test-workspace",
                "clientId": "test-client",
                "clientSecret": "test-secret",
            },
            {"workspace": "updated-workspace", "clientId": "updated-client"},
        ),
        (
            "gitlab",
            {"url": "http://localhost:9", "personalAccessToken": "test-token"},
            {"url": "http://localhost:9"},
        ),
    ],
)
def test_alm_settings_lifecycle(smoke_client, provider, create_params, update_params):
    """Exercise local settings storage without real provider credentials or requests."""
    settings = smoke_client.alm_settings
    key = "api-client-test-" + uuid.uuid4().hex
    renamed = key + "-renamed"
    getattr(settings, f"create_{provider}")(key=key, **create_params).raise_for_status()
    try:
        response = settings.count_binding(almSetting=key)
        response.raise_for_status()
        assert response.json()["projects"] == 0

        getattr(settings, f"update_{provider}")(
            key=key, newKey=renamed, **update_params
        ).raise_for_status()
        key = renamed
        response = settings.count_binding(almSetting=key)
        response.raise_for_status()
        assert response.json()["projects"] == 0
    finally:
        settings.delete_setting(key=key).raise_for_status()

    assert settings.validate(key=key).status_code == 404


def test_project_search_and_pagination(smoke_client):
    key = "client-pages-" + uuid.uuid4().hex
    response = smoke_client.projects.create_project(
        key, key, main_branch="trunk", visibility="private"
    )
    response.raise_for_status()
    try:
        project = next(
            item
            for item in smoke_client.projects.iter_projects(q=key, page_size=1)
            if item["key"] == key
        )
        assert project["visibility"] == "private"
        links = smoke_client.project_links
        links.create_project_link(
            project_key=key, name="Docs", url="https://docs.example.org"
        ).raise_for_status()
        found = links.search_project_links(project_key=key)
        found.raise_for_status()
        assert any(link["name"] == "Docs" for link in found.json()["links"])
        gate = smoke_client.quality_gates.get_quality_gate_by_project(project=key)
        gate.raise_for_status()
        assert gate.json()["qualityGate"]["name"]
    finally:
        smoke_client.projects.delete_project(key).raise_for_status()


def test_v2_document_and_user_search(smoke_client):
    response = smoke_client.web_services.openapi()
    response.raise_for_status()
    assert response.json()["paths"]
    users = smoke_client.users_v2.search_users(pageSize=1)
    users.raise_for_status()
    assert len(users.json()["users"]) == 1


def test_discovered_routes_match_both_catalogs(smoke_client):
    v1 = smoke_client.web_services.list_web_services(include_internals=True).json()
    v2 = smoke_client.web_services.openapi().json()
    expected = {
        ("POST" if action.get("post") else "GET", service["path"] + "/" + action["key"])
        for service in v1["webServices"]
        for action in service["actions"]
    }
    expected.update(
        (verb.upper(), "api/v2/" + path.strip("/").removeprefix("api/v2/"))
        for path, operations in v2["paths"].items()
        for verb in operations
        if verb.upper()
        in {"GET", "POST", "PUT", "PATCH", "DELETE", "HEAD", "OPTIONS", "TRACE"}
    )
    operations = smoke_client.discover(include_internal=True)
    assert set(operations) == expected
    response = operations["GET", "api/authentication/validate"].call()
    response.raise_for_status()
    assert response.json()["valid"]
