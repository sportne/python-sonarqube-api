# API coverage by edition

## Community Build

The compatibility workflow compares named Python wrappers with the server's V1 action metadata and V2 OpenAPI operations. A match requires the same HTTP method and path. The workflow fails on a missing public, non-deprecated operation. Its artifacts contain the full catalogs and the comparison.

| Community Build | Public V1 actions with named wrappers | Public V2 operations with named wrappers | All advertised operations, including deprecated and internal |
| --- | ---: | ---: | ---: |
| 26.11.0.134175 | 191 / 191 | 40 / 40 | 368 |
| 26.12.0.136340 | 191 / 191 | 41 / 41 | 376 |

Use `sonar.discover(include_internal=True)` for callable entries across both catalogs. The compatibility suite compares those entries with every advertised method and path. Separate live tests exercise authentication, token issuance and revocation, DevOps setting changes, project creation with branch and visibility settings, project links by key, pagination, quality-gate lookup and V2 user creation, search and deactivation. The scanner-backed suite analyzes a Python project, creates a custom rule from an HTML template, and executes all nine examples. Individual operations still require the corresponding server feature, permissions and valid inputs.

## Commercial editions

The methods below follow SonarSource's published Web Services client contracts and administration guides. Their tests verify outgoing requests with a mock transport. Availability depends on the installed edition, version, add-ons and permissions. SonarSource serves each installation's full reference from its help menu. [Web API guide](https://docs.sonarsource.com/sonarqube-server/extension-guide/web-api) · [Published Web Services client sources](https://repo.maven.apache.org/maven2/org/sonarsource/sonarqube/sonar-ws/26.12.0.136340/sonar-ws-26.12.0.136340-sources.jar)

| Workflow | Python entry points and wire format |
| --- | --- |
| Project Move | `project_dump.export_project_dump(key=...)`, `get_project_dump_status(key=...)`, and `import_project_dump(key=...)`. The import POST identifies a dump already staged on the destination server. [Project Move](project_dump.md) |
| DevOps provisioning | `dop_translation_v2.add_github_permission_mapping`, `add_gitlab_permission_mapping`, `update_gitlab_permission_mapping`, and `run_gitlab_synchronization`. GitHub uses the JSON field `role`. GitLab uses `gitlabRole` and merge-patch JSON for updates. |
| Governance reports | `governance_reports.download`, `status`, `subscribe`, `unsubscribe`, `update_frequency`, and `update_recipients`. Identify the project or portfolio by key or ID. These routes are marked internal in the published client. |
| Regulatory and security reports | `regulatory_reports.download(project, branch=...)` returns the archive response. `security_reports.show(project, standard, include_distribution=True)` returns the report response. These routes are marked internal in the published client. |
| Software composition analysis | `sca_v2.get_sbom_reports` and `sca_v2.get_risk_reports` are existing wrappers for the corresponding add-on. [SCA API](sca_v2.md) |
| Portfolios and applications | See [portfolio operations](views.md) and [application operations](applications.md) for the existing named methods. |

To compare another edition offline, export `api/webservices/list?include_internals=true` and `api/v2/api-docs` from its reference. Run `python scripts/audit_api_coverage.py --metadata-file webservices.json --openapi-file openapi.json --fail-on-public-missing`. The comparison needs no server credentials when reading exported files.
