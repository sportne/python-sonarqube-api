from typing import TYPE_CHECKING

from requests import Response

if TYPE_CHECKING:
    from .client import SonarQubeClient


class SonarQubeMarketplaceV2:
    def __init__(self, client: "SonarQubeClient") -> None:
        self.client = client

    def bill_azure_account(self) -> Response:
        """Bills user's Azure account with the cost of SonarQube Server license."""
        return self.client._post("api/v2/marketplace/azure/billing")
