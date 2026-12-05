from typing import TYPE_CHECKING

from requests import Response

if TYPE_CHECKING:
    from .client import SonarQubeClient


class SonarQubeComponentsV2:
    def __init__(self, client: "SonarQubeClient") -> None:
        self.client = client

    def get_projects(
        self,
        *,
        ids: list[str] | None = None,
        keys: list[str] | None = None,
        tags: list[str] | None = None,
        page_index: int | None = None,
        page_size: int | None = None,
    ) -> Response:
        """Get projects.

        :param ids: Project IDs to query by.
        :param keys: Project keys to query by.
        :param tags: Match projects with any of these tags.
        :param page_index: The 1-based page index.
        :param page_size: Page size. Use 0 to return only the total.
        """
        fields = {
            "ids": ids,
            "keys": keys,
            "tags": tags,
            "pageIndex": page_index,
            "pageSize": page_size,
        }
        params = {
            key: value
            for key, value in fields.items()
            if value is not None and value != ""
        }
        return self.client._get("api/v2/components/projects", params=params)
