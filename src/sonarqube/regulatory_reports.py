from typing import TYPE_CHECKING

from requests import Response

if TYPE_CHECKING:
    from .client import SonarQubeClient


class SonarQubeRegulatoryReports:
    """Server reporting operations documented by the SonarSource Web Services client."""

    def __init__(self, client: "SonarQubeClient") -> None:
        self.client = client

    def download(self, project: str, *, branch: str | None = None) -> Response:
        """Download the regulatory report archive.

        :param project: Project key.
        :param branch: Branch to report on.
        """
        fields = {"project": project, "branch": branch}
        params = {key: value for key, value in fields.items() if value is not None}
        return self.client._get("api/regulatory_reports/download", params=params)
