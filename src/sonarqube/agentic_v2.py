from typing import TYPE_CHECKING

from requests import Response

if TYPE_CHECKING:
    from .client import SonarQubeClient


class SonarQubeAgenticV2:
    def __init__(self, client: "SonarQubeClient") -> None:
        self.client = client

    def search_jobs(
        self,
        *,
        id: str | None = None,
        status: str | None = None,
        type_: str | None = None,
        created_after: str | None = None,
        created_before: str | None = None,
        page_size: int | None = None,
        page_index: int | None = None,
    ) -> Response:
        """Search agentic jobs.

        :param id: Comma-separated list of job ids to filter on.
        :param status: Comma-separated list of statuses to filter on.
        :param type_: Comma-separated list of agent types to filter on.
        :param created_after: Only return jobs created on or after this date (or date-time), e.g. 2026-01-01 or 2026-01-01T12:00:00+0000.
        :param created_before: Only return jobs created on or before this date (or date-time), e.g. 2026-01-01 or 2026-01-01T12:00:00+0000.
        :param page_size: Number of results per page. A value of 0 will only return the pagination information.
        :param page_index: 1-based page index
        """
        fields = {
            "id": id,
            "status": status,
            "type": type_,
            "createdAfter": created_after,
            "createdBefore": created_before,
            "pageSize": page_size,
            "pageIndex": page_index,
        }
        params = {
            key: value
            for key, value in fields.items()
            if value is not None and value != ""
        }
        return self.client._get("api/v2/agentic/jobs", params=params)
