from unittest.mock import Mock, patch

import pytest
from requests import HTTPError

from sonarqube import SonarQube


def test_context_timeout_and_server_relative_requests():
    with SonarQube("https://server.example/sonar/", timeout=10) as client:
        with (
            patch.object(client.session, "request") as send,
            patch.object(client.session, "close") as close,
        ):
            with client:
                result = client.request("GET", "/api/example", timeout=2)
                assert result is send.return_value
                send.assert_called_once_with(
                    "GET", "https://server.example/sonar/api/example", timeout=2
                )
                with pytest.raises(ValueError):
                    client.request("GET", "https://another.example/path")
            close.assert_called_once()
        with patch.object(client.session, "get") as get:
            client.projects.search_projects()
            get.assert_called_once_with(
                "https://server.example/sonar/api/projects/search",
                timeout=10,
                params={},
            )


def test_project_iteration_fetches_only_the_pages_consumed():
    with (
        SonarQube("https://server.example") as client,
        patch.object(client.projects, "search_projects") as search,
    ):
        pages = [Mock(), Mock()]
        for page, rows in zip(pages, [[{"key": "a"}], [{"key": "b"}]], strict=True):
            page.json.return_value = {
                "components": rows,
                "paging": {"pageSize": 1, "total": 2},
            }
        search.side_effect = pages
        results = client.projects.iter_projects(page_size=1)
        assert next(results)["key"] == "a"
        assert search.call_count == 1
        assert list(results) == [{"key": "b"}]
        search.assert_called_with(None, p=2, ps=1)


def test_project_iteration_propagates_server_errors():
    with (
        SonarQube("https://server.example") as client,
        patch.object(client.projects, "search_projects") as search,
    ):
        search.return_value.raise_for_status.side_effect = HTTPError("forbidden")
        with pytest.raises(HTTPError):
            list(client.projects.iter_projects())


def test_named_quality_profile_and_gate_identifiers():
    with (
        SonarQube("https://server.example") as client,
        patch.object(client.session, "post") as post,
    ):
        client.quality_gates.add_group_to_quality_gate(
            gateName="Production", groupName="Reviewers"
        )
        assert post.call_args.kwargs == {
            "data": {"gateName": "Production", "groupName": "Reviewers"}
        }
        client.quality_profiles.set_default_quality_profile(
            language="py", qualityProfile="Python"
        )
        assert post.call_args.kwargs == {
            "data": {"language": "py", "qualityProfile": "Python"}
        }


def test_server_staged_import_and_documented_provisioning_requests():
    with (
        SonarQube("https://server.example") as client,
        patch.object(client.session, "post") as post,
    ):
        client.project_dump.import_project_dump(key="demo")
        post.assert_called_with(
            "https://server.example/api/project_dump/import", data={"key": "demo"}
        )
        for provider, field in [("github", "role"), ("gitlab", "gitlabRole")]:
            getattr(
                client.dop_translation_v2, "add_" + provider + "_permission_mapping"
            )("reader", {"user": True})
            assert post.call_args.kwargs == {
                "json": {field: "reader", "permissions": {"user": True}}
            }
        client.dop_translation_v2.run_gitlab_synchronization()
        post.assert_called_with(
            "https://server.example/api/v2/dop-translation/gitlab-synchronization-runs"
        )
        with patch.object(client.session, "patch") as update:
            client.dop_translation_v2.update_gitlab_permission_mapping(
                "Guest", {"user": False}
            )
            update.assert_called_with(
                "https://server.example/api/v2/dop-translation/gitlab-permission-mappings/guest",
                json={"gitlabRole": "Guest", "permissions": {"user": False}},
                headers={"Content-Type": "application/merge-patch+json"},
            )


@pytest.mark.parametrize(
    "name,verb",
    [
        ("download", "get"),
        ("status", "get"),
        ("subscribe", "post"),
        ("unsubscribe", "post"),
        ("update_frequency", "post"),
        ("update_recipients", "post"),
    ],
)
def test_governance_report_contract(name, verb):
    with (
        SonarQube("https://server.example") as client,
        patch.object(client.session, verb) as send,
    ):
        args = {"component_key": "acme"}
        expected = {"componentKey": "acme"}
        if name.startswith("update_"):
            field = name.removeprefix("update_")
            args[field] = expected[field] = "value"
        getattr(client.governance_reports, name)(**args)
        send.assert_called_once_with(
            "https://server.example/api/governance_reports/" + name,
            **{"params" if verb == "get" else "data": expected},
        )


def test_download_regulatory_and_query_security_reports():
    with (
        SonarQube("https://server.example") as client,
        patch.object(client.session, "get") as send,
    ):
        client.regulatory_reports.download("app", branch="main")
        send.assert_called_once_with(
            "https://server.example/api/regulatory_reports/download",
            params={"project": "app", "branch": "main"},
        )
        client.security_reports.show("app", "owaspTop10", include_distribution=False)
        send.assert_called_with(
            "https://server.example/api/security_reports/show",
            params={
                "project": "app",
                "standard": "owaspTop10",
                "includeDistribution": "false",
            },
        )


def test_discovery_preserves_parameter_metadata_and_encodes_paths_and_bodies():
    with SonarQube("https://server.example") as client:
        with (
            patch.object(client.web_services, "list_web_services") as v1,
            patch.object(client.web_services, "openapi") as v2,
        ):
            v1.return_value.json.return_value = {
                "webServices": [
                    {
                        "path": "api/example",
                        "actions": [
                            {
                                "key": "save",
                                "post": True,
                                "params": [{"key": "login", "required": True}],
                            },
                            {"key": "private", "internal": True},
                        ],
                    }
                ]
            }
            v2.return_value.json.return_value = {
                "paths": {
                    "/example/{id}": {
                        "parameters": [],
                        "patch": {
                            "requestBody": {
                                "content": {"application/merge-patch+json": {}}
                            }
                        },
                        "delete": {"x-sonar-internal": "true"},
                    }
                }
            }
            ops = client.discover()
            assert set(ops) == {
                ("POST", "api/example/save"),
                ("PATCH", "api/v2/example/{id}"),
            }
            assert ops["POST", "api/example/save"].definition["params"][0]["required"]
            assert len(client.discover(include_internal=True)) == 4
            assert len(client.discover(include_v2=False)) == 1
        with patch.object(client.session, "request") as send:
            ops["POST", "api/example/save"].call(params={"login": "alice"})
            send.assert_called_with(
                "POST",
                "https://server.example/api/example/save",
                data={"login": "alice"},
            )
            patch_op = ops["PATCH", "api/v2/example/{id}"]
            patch_op.call(path_params={"id": "a/b"}, json={"name": "Alice"})
            send.assert_called_with(
                "PATCH",
                "https://server.example/api/v2/example/a%2Fb",
                json={"name": "Alice"},
                headers={"Content-Type": "application/merge-patch+json"},
            )
            with pytest.raises(ValueError):
                patch_op.call(json={})


def test_optional_v1_fields_use_the_documented_wire_names():
    with (
        SonarQube("https://server.example") as client,
        patch.object(client.session, "get") as get,
        patch.object(client.session, "post") as post,
    ):
        client.projects.create_project(
            "demo", "Demo", main_branch="trunk", visibility="private"
        )
        assert post.call_args.kwargs["data"] == {
            "project": "demo",
            "name": "Demo",
            "mainBranch": "trunk",
            "visibility": "private",
        }
        client.alm_integrations.search_bitbucketserver_repos(
            "devops", start=0, page_size=25
        )
        assert get.call_args.kwargs["params"] == {
            "almSetting": "devops",
            "start": 0,
            "pageSize": 25,
        }
        client.permissions.apply_permission_template_to_project(
            template_id="template-id", project_id="project-id"
        )
        assert post.call_args.kwargs["data"] == {
            "templateId": "template-id",
            "projectId": "project-id",
        }
        client.project_links.create_project_link(
            name="Docs", url="https://docs.example", project_key="demo"
        )
        assert post.call_args.kwargs["data"] == {
            "name": "Docs",
            "url": "https://docs.example",
            "projectKey": "demo",
        }
        client.quality_profiles.activate_rule_in_quality_profile(
            "profile", "rule", prioritized_rule=False
        )
        assert post.call_args.kwargs["data"] == {
            "key": "profile",
            "rule": "rule",
            "prioritizedRule": "false",
        }
