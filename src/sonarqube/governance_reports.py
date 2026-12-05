from typing import TYPE_CHECKING

from requests import Response

if TYPE_CHECKING:
    from .client import SonarQubeClient


class SonarQubeGovernanceReports:
    """Server reporting operations documented by the SonarSource Web Services client."""

    def __init__(self, client: "SonarQubeClient") -> None:
        self.client = client

    def download(
        self, *, component_key: str | None = None, component_id: str | None = None
    ) -> Response:
        """Download the PDF report.

        :param component_key: Project or portfolio key.
        :param component_id: Project or portfolio ID.
        """
        fields = {"componentKey": component_key, "componentId": component_id}
        params = {key: value for key, value in fields.items() if value is not None}
        return self.client._get("api/governance_reports/download", params=params)

    def status(
        self, *, component_key: str | None = None, component_id: str | None = None
    ) -> Response:
        """Get report generation status.

        :param component_key: Project or portfolio key.
        :param component_id: Project or portfolio ID.
        """
        fields = {"componentKey": component_key, "componentId": component_id}
        params = {key: value for key, value in fields.items() if value is not None}
        return self.client._get("api/governance_reports/status", params=params)

    def subscribe(
        self, *, component_key: str | None = None, component_id: str | None = None
    ) -> Response:
        """Subscribe to report delivery.

        :param component_key: Project or portfolio key.
        :param component_id: Project or portfolio ID.
        """
        fields = {"componentKey": component_key, "componentId": component_id}
        params = {key: value for key, value in fields.items() if value is not None}
        return self.client._post("api/governance_reports/subscribe", params=params)

    def unsubscribe(
        self, *, component_key: str | None = None, component_id: str | None = None
    ) -> Response:
        """Unsubscribe from report delivery.

        :param component_key: Project or portfolio key.
        :param component_id: Project or portfolio ID.
        """
        fields = {"componentKey": component_key, "componentId": component_id}
        params = {key: value for key, value in fields.items() if value is not None}
        return self.client._post("api/governance_reports/unsubscribe", params=params)

    def update_frequency(
        self,
        frequency: str,
        *,
        component_key: str | None = None,
        component_id: str | None = None,
    ) -> Response:
        """Change the delivery frequency.

        :param component_key: Project or portfolio key.
        :param component_id: Project or portfolio ID.
        :param frequency: Report delivery frequency accepted by the server.
        """
        fields = {
            "componentKey": component_key,
            "componentId": component_id,
            "frequency": frequency,
        }
        params = {key: value for key, value in fields.items() if value is not None}
        return self.client._post(
            "api/governance_reports/update_frequency", params=params
        )

    def update_recipients(
        self,
        recipients: list[str] | str,
        *,
        component_key: str | None = None,
        component_id: str | None = None,
    ) -> Response:
        """Change the report recipients.

        :param component_key: Project or portfolio key.
        :param component_id: Project or portfolio ID.
        :param recipients: Recipients in the format accepted by the server.
        """
        fields = {
            "componentKey": component_key,
            "componentId": component_id,
            "recipients": (
                recipients if isinstance(recipients, str) else ",".join(recipients)
            ),
        }
        params = {key: value for key, value in fields.items() if value is not None}
        return self.client._post(
            "api/governance_reports/update_recipients", params=params
        )
