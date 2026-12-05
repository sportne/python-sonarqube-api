from typing import TYPE_CHECKING

from requests import Response

if TYPE_CHECKING:
    from .client import SonarQubeClient


class SonarQubeOnboardingV2:
    def __init__(self, client: "SonarQubeClient") -> None:
        self.client = client

    def get_onboarding_statistics(
        self,
        *,
        organization_key: str | None = None,
        start_date: str | None = None,
        end_date: str | None = None,
    ) -> Response:
        """Get onboarding statistics.

        :param organization_key: organizationKey
        :param start_date: startDate
        :param end_date: endDate
        """
        fields = {
            "organizationKey": organization_key,
            "startDate": start_date,
            "endDate": end_date,
        }
        params = {
            key: value
            for key, value in fields.items()
            if value is not None and value != ""
        }
        return self.client._get("api/v2/onboarding/statistics", params=params)

    def get_onboarding_projects(
        self,
        *,
        organization_key: str | None = None,
        q: str | None = None,
        scan_status: str | None = None,
        analysis_mode: str | None = None,
        page_index: int | None = None,
        page_size: int | None = None,
    ) -> Response:
        """Get onboarding projects.

        :param organization_key: organizationKey
        :param q: q
        :param scan_status: scanStatus
        :param analysis_mode: analysisMode
        :param page_index: pageIndex
        :param page_size: pageSize
        """
        fields = {
            "organizationKey": organization_key,
            "q": q,
            "scanStatus": scan_status,
            "analysisMode": analysis_mode,
            "pageIndex": page_index,
            "pageSize": page_size,
        }
        params = {
            key: value
            for key, value in fields.items()
            if value is not None and value != ""
        }
        return self.client._get("api/v2/onboarding/projects", params=params)

    def get_onboarding_overview(
        self, *, organization_key: str | None = None
    ) -> Response:
        """Get onboarding overview.

        :param organization_key: organizationKey
        """
        fields = {
            "organizationKey": organization_key,
        }
        params = {
            key: value
            for key, value in fields.items()
            if value is not None and value != ""
        }
        return self.client._get("api/v2/onboarding/overview", params=params)

    def list_organizations(
        self,
        enterprise_id: str,
        *,
        q: str | None = None,
        sort: str | None = None,
        direction: str | None = None,
        page_index: int | None = None,
        page_size: int | None = None,
    ) -> Response:
        """List organizations and their onboarding progress.

        :param enterprise_id: Enterprise UUID.
        :param q: Filter by organization name.
        :param sort: NAME or PROGRESS.
        :param direction: ASC or DESC.
        :param page_index: One-based page number.
        :param page_size: Number of entries per page (1 to 250).
        """
        fields = {
            "enterpriseId": enterprise_id,
            "q": q,
            "sort": sort,
            "direction": direction,
            "pageIndex": page_index,
            "pageSize": page_size,
        }
        params = {key: value for key, value in fields.items() if value is not None}
        return self.client._get("api/v2/onboarding/organizations", params=params)
