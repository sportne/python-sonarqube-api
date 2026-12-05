from typing import TYPE_CHECKING
from urllib.parse import quote

from requests import Response

if TYPE_CHECKING:
    from .client import SonarQubeClient


class SonarQubeDopTranslationV2:
    def __init__(self, client: "SonarQubeClient") -> None:
        self.client = client

    def create_project(
        self,
        projectKey,
        projectName,
        devOpsPlatformSettingId,
        repositoryIdentifier,
        monorepo,
        **kwargs,
    ):
        """
        Create a SonarQube project with the information from the provided DevOps platform project.
        :param projectKey: Key of the project to create.
        :param projectName: Name of the project to create.
        :param devOpsPlatformSettingId: Identifier of DevOps platform configuration to use.
        :param repositoryIdentifier: Identifier of the DevOps platform repository to import.
        :param monorepo: True if project is part of a mono repo.
        :param kwargs: Additional parameters
        """
        params = {
            "projectKey": projectKey,
            "projectName": projectName,
            "devOpsPlatformSettingId": devOpsPlatformSettingId,
            "repositoryIdentifier": repositoryIdentifier,
            "monorepo": monorepo,
        }
        params.update(kwargs)
        return self.client._post("api/v2/dop-translation/bound-projects", json=params)

    def list_dop_settings(self):
        """
        List all DevOps Platform Integration settings.
        """
        return self.client._get("api/v2/dop-translation/dop-settings")

    def create_or_update_bound_project(
        self,
        project_key: str,
        project_name: str,
        dev_ops_platform_setting_id: str,
        repository_identifier: str,
        monorepo: bool,
        *,
        project_identifier: str | None = None,
        new_code_definition_type: str | None = None,
        new_code_definition_value: str | None = None,
        summary_comment_enabled: bool | None = None,
        inline_annotations_enabled: bool | None = None,
    ) -> Response:
        """Create or update a bound SonarQube project.

        :param project_key: Key of the project to create
        :param project_name: Name of the project to create
        :param dev_ops_platform_setting_id: Identifier of DevOps platform configuration to use. Use /dop-translation/dop-settings to retrieve the settings and their ID
        :param repository_identifier: Identifier of the DevOps platform repository to import: - repository slug for GitHub and Bitbucket (Cloud and Server) - repository id for GitLab - repository name for Azure DevOps
        :param project_identifier: Identifier of the DevOps platform project in which the repository is located. This is only needed for Azure and BitBucket Server platforms
        :param new_code_definition_type: Project New Code Definition Type New code definitions of the following types are allowed: - PREVIOUS_VERSION - NUMBER_OF_DAYS - REFERENCE_BRANCH - will default to the main branch.
        :param new_code_definition_value: Project New Code Definition Value For each new code definition type, a different value is expected: - no value, when the new code definition type is PREVIOUS_VERSION and REFERENCE_BRANCH - a number between 1 and 90, when the new code definition type is NUMBER_OF_DAYS
        :param monorepo: True if project is part of a mono repo.
        :param summary_comment_enabled: For GitHub bindings only: enable/disable posting the analysis summary as a Pull Request comment. When rebinding an existing project, omit to preserve the current value. Defaults to true on new bindings.
        :param inline_annotations_enabled: For Azure DevOps bindings only: enable/disable inline annotations during Pull Request decoration. When rebinding an existing project, omit to preserve the current value. Defaults to true on new bindings.
        """
        fields = {
            "projectKey": project_key,
            "projectName": project_name,
            "devOpsPlatformSettingId": dev_ops_platform_setting_id,
            "repositoryIdentifier": repository_identifier,
            "projectIdentifier": project_identifier,
            "newCodeDefinitionType": new_code_definition_type,
            "newCodeDefinitionValue": new_code_definition_value,
            "monorepo": monorepo,
            "summaryCommentEnabled": summary_comment_enabled,
            "inlineAnnotationsEnabled": inline_annotations_enabled,
        }
        payload = {
            key: value
            for key, value in fields.items()
            if value is not None and value != ""
        }
        return self.client._put("api/v2/dop-translation/bound-projects", json=payload)

    def add_github_permission_mapping(
        self, role: str, permissions: dict[str, bool]
    ) -> Response:
        """Configure permissions for a GitHub role.

        :param role: GitHub role name.
        :param permissions: SonarQube permission flags, for example codeViewer.
        """
        return self.client._post(
            "api/v2/dop-translation/github-permission-mappings",
            json={"role": role, "permissions": permissions},
        )

    def add_gitlab_permission_mapping(
        self, role: str, permissions: dict[str, bool]
    ) -> Response:
        """Configure a new GitLab role mapping.

        :param role: GitLab role name.
        :param permissions: SonarQube permission flags.
        """
        return self.client._post(
            "api/v2/dop-translation/gitlab-permission-mappings",
            json={"gitlabRole": role, "permissions": permissions},
        )

    def update_gitlab_permission_mapping(
        self, role: str, permissions: dict[str, bool]
    ) -> Response:
        """Update permissions for an existing GitLab role.

        :param role: GitLab role name.
        :param permissions: SonarQube permission flags.
        """
        return self.client._patch(
            f"api/v2/dop-translation/gitlab-permission-mappings/{quote(role.lower(), safe='')}",
            json={"gitlabRole": role, "permissions": permissions},
            headers={"Content-Type": "application/merge-patch+json"},
        )

    def run_gitlab_synchronization(self) -> Response:
        """Request synchronization from the configured GitLab provider."""
        return self.client._post("api/v2/dop-translation/gitlab-synchronization-runs")
