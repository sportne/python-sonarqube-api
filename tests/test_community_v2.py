from unittest.mock import patch

import pytest

from sonarqube import SonarQubeClient


@pytest.mark.parametrize(
    "resource, name, arguments, method, path, options",
    [
        (
            "onboarding_v2",
            "list_organizations",
            {"enterprise_id": "sample", "page_size": 10},
            "get",
            "api/v2/onboarding/organizations",
            {"params": {"enterpriseId": "sample", "pageSize": 10}},
        ),
        (
            "dop_translation_v2",
            "create_or_update_bound_project",
            {
                "project_key": "sample",
                "project_name": "sample",
                "dev_ops_platform_setting_id": "sample",
                "repository_identifier": "sample",
                "monorepo": True,
            },
            "put",
            "api/v2/dop-translation/bound-projects",
            {
                "json": {
                    "projectKey": "sample",
                    "projectName": "sample",
                    "devOpsPlatformSettingId": "sample",
                    "repositoryIdentifier": "sample",
                    "monorepo": True,
                }
            },
        ),
        (
            "marketplace_v2",
            "bill_azure_account",
            {},
            "post",
            "api/v2/marketplace/azure/billing",
            {},
        ),
        (
            "onboarding_v2",
            "get_onboarding_statistics",
            {},
            "get",
            "api/v2/onboarding/statistics",
            {"params": {}},
        ),
        (
            "onboarding_v2",
            "get_onboarding_projects",
            {},
            "get",
            "api/v2/onboarding/projects",
            {"params": {}},
        ),
        (
            "onboarding_v2",
            "get_onboarding_overview",
            {},
            "get",
            "api/v2/onboarding/overview",
            {"params": {}},
        ),
        (
            "history_v2",
            "get_project_measures",
            {"metric_key": "sample"},
            "get",
            "api/v2/history/project-measures",
            {"params": {"metricKey": "sample"}},
        ),
        (
            "history_v2",
            "get_project_issue_resolution",
            {"statistic": "sample"},
            "get",
            "api/v2/history/project-issue-resolution",
            {"params": {"statistic": "sample"}},
        ),
        (
            "history_v2",
            "get_project_issue_counts",
            {},
            "get",
            "api/v2/history/project-issue-counts",
            {"params": {}},
        ),
        (
            "history_v2",
            "get_measures_history",
            {
                "entity_type": "sample",
                "entity_id": "sample",
                "metric_keys": ["metric"],
                "start_date": "sample",
            },
            "get",
            "api/v2/history/measures-history",
            {
                "params": {
                    "entityType": "sample",
                    "entityId": "sample",
                    "metricKeys": ["metric"],
                    "startDate": "sample",
                }
            },
        ),
        (
            "history_v2",
            "get_issue_resolution_history",
            {
                "entity_id": "sample",
                "entity_type": "sample",
                "statistic": "sample",
                "start_date": "sample",
            },
            "get",
            "api/v2/history/issue-resolution-history",
            {
                "params": {
                    "entityId": "sample",
                    "entityType": "sample",
                    "statistic": "sample",
                    "startDate": "sample",
                }
            },
        ),
        (
            "history_v2",
            "get_issue_density_history",
            {"entity_id": "sample", "entity_type": "sample", "start_date": "sample"},
            "get",
            "api/v2/history/issue-density-history",
            {
                "params": {
                    "entityId": "sample",
                    "entityType": "sample",
                    "startDate": "sample",
                }
            },
        ),
        (
            "history_v2",
            "get_issue_count_history",
            {"entity_id": "sample", "entity_type": "sample", "start_date": "sample"},
            "get",
            "api/v2/history/issue-count-history",
            {
                "params": {
                    "entityId": "sample",
                    "entityType": "sample",
                    "startDate": "sample",
                }
            },
        ),
        (
            "dashboards_v2",
            "list_built_in_dashboards",
            {},
            "get",
            "api/v2/dashboards/built-ins",
            {"params": {}},
        ),
        (
            "dashboards_v2",
            "get_built_in_dashboard",
            {"key": "sample"},
            "get",
            "api/v2/dashboards/built-ins/sample",
            {},
        ),
        (
            "components_v2",
            "get_projects",
            {},
            "get",
            "api/v2/components/projects",
            {"params": {}},
        ),
        ("agentic_v2", "search_jobs", {}, "get", "api/v2/agentic/jobs", {"params": {}}),
    ],
)
def test_v2_request(resource, name, arguments, method, path, options):
    with SonarQubeClient("https://sonar.example") as client:
        with patch.object(client, "_" + method) as send:
            assert (
                getattr(getattr(client, resource), name)(**arguments)
                is send.return_value
            )
            send.assert_called_once_with(path, **options)
