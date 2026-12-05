from typing import TYPE_CHECKING
from urllib.parse import quote

from requests import Response

if TYPE_CHECKING:
    from .client import SonarQubeClient


class SonarQubeDashboardsV2:
    def __init__(self, client: "SonarQubeClient") -> None:
        self.client = client

    def list_built_in_dashboards(
        self,
        *,
        q: str | None = None,
        resource_type: str | None = None,
        page_index: int | None = None,
        page_size: int | None = None,
    ) -> Response:
        """List built-in dashboards.

        :param q: q
        :param resource_type: resourceType
        :param page_index: pageIndex
        :param page_size: pageSize
        """
        fields = {
            "q": q,
            "resourceType": resource_type,
            "pageIndex": page_index,
            "pageSize": page_size,
        }
        params = {
            key: value
            for key, value in fields.items()
            if value is not None and value != ""
        }
        return self.client._get("api/v2/dashboards/built-ins", params=params)

    def get_built_in_dashboard(self, key: str) -> Response:
        """Get a built-in dashboard.

        :param key: key
        """
        return self.client._get(f"api/v2/dashboards/built-ins/{quote(key, safe='')}")
