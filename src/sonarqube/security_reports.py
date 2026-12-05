from typing import TYPE_CHECKING

from requests import Response

if TYPE_CHECKING:
    from .client import SonarQubeClient


class SonarQubeSecurityReports:
    """Server reporting operations documented by the SonarSource Web Services client."""

    def __init__(self, client: "SonarQubeClient") -> None:
        self.client = client

    def show(
        self,
        project: str,
        standard: str,
        *,
        branch: str | None = None,
        include_distribution: bool | None = None,
    ) -> Response:
        """Get the security report for a project and standard.

        :param project: Project key.
        :param branch: Branch to report on.
        :param standard: Security standard identifier.
        :param include_distribution: Include the distribution by category.
        """
        fields = {
            "project": project,
            "branch": branch,
            "standard": standard,
            "includeDistribution": include_distribution,
        }
        params = {key: value for key, value in fields.items() if value is not None}
        return self.client._get("api/security_reports/show", params=params)
