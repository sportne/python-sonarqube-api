import uuid


def test_rules_search(sonarqube_client):
    response = sonarqube_client.rules.search_rules(languages="py")
    assert response.status_code == 200
    assert "rules" in response.json()


def test_project_analyses_search(sonarqube_client):
    # This might return empty as we haven't run an analysis, but the API should work
    project_key = "test-project-analyses"
    try:
        sonarqube_client.projects.create_project(
            project_key=project_key, name="Test Project Analyses"
        )
        response = sonarqube_client.project_analyses.search_project_analyses(
            project=project_key
        )
        assert response.status_code == 200
        assert "analyses" in response.json()
    finally:
        try:
            sonarqube_client.projects.delete_project(project_key=project_key)
        except Exception:
            pass


def test_create_custom_rule_from_template(sonarqube_client):
    key = "integration_" + uuid.uuid4().hex
    response = sonarqube_client.rules.create_rule(
        custom_key=key,
        name="Integration HTML rule",
        markdown_description="Check a named HTML attribute.",
        template_key="Web:IllegalAttributeCheck",
        params="attributes=obsolete",
    )
    response.raise_for_status()
    rule = response.json()["rule"]["key"]
    try:
        shown = sonarqube_client.rules.show_rule(rule)
        shown.raise_for_status()
        assert shown.json()["rule"]["name"] == "Integration HTML rule"
    finally:
        sonarqube_client.rules.delete_rule(rule).raise_for_status()
