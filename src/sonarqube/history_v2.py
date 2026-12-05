from typing import TYPE_CHECKING

from requests import Response

if TYPE_CHECKING:
    from .client import SonarQubeClient


class SonarQubeHistoryV2:
    def __init__(self, client: "SonarQubeClient") -> None:
        self.client = client

    def get_project_measures(
        self,
        metric_key: str,
        *,
        metric_value: str | None = None,
        name_contains: str | None = None,
        page_index: int | None = None,
        page_size: int | None = None,
        portfolio_id: str | None = None,
        entity_type: str | None = None,
        entity_id: str | None = None,
        reference_date: str | None = None,
        sort: list[str] | None = None,
        require_value: bool | None = None,
    ) -> Response:
        """Get current project measure values.

        :param metric_key: Metric key
        :param metric_value: Filter by metric value (exact match). Only supports primitive metric types. It does not support metrics of type DISTR or DATA.
        :param name_contains: Search query for project names, case insensitive
        :param page_index: Index of the page to fetch
        :param page_size: Size of the page to fetch.
        :param portfolio_id: Legacy portfolio ID. Either portfolioId or both entityType and entityId must be provided, but not both forms.
        :param entity_type: Type of the selection whose projects are returned as a flattened list. Must be provided together with entityId and cannot be combined with portfolioId.
        :param entity_id: Portfolio ID or application branch ID, according to entityType. Must be provided together with entityType and cannot be combined with portfolioId.
        :param reference_date: The date from which to return reference measure values for computing trends. If omitted, reference values will not be returned in the response.
        :param sort: Defines the sort order of project measures. The value is a comma-separated list of fields to sort by. Each field is prefixed with '+' (URL encoded) for ascending or '-' for descending. Valid sort fields are 'measure.currentValue' and 'projectName'. Sorting is done in lexicographical order, i.e. subsequent sort fields are used as tie breakers.
        :param require_value: Only return projects with a non-null metric value.
        """
        fields = {
            "metricKey": metric_key,
            "metricValue": metric_value,
            "nameContains": name_contains,
            "pageIndex": page_index,
            "pageSize": page_size,
            "portfolioId": portfolio_id,
            "entityType": entity_type,
            "entityId": entity_id,
            "referenceDate": reference_date,
            "sort": sort,
            "requireValue": require_value,
        }
        params = {
            key: value
            for key, value in fields.items()
            if value is not None and value != ""
        }
        return self.client._get("api/v2/history/project-measures", params=params)

    def get_project_issue_resolution(
        self,
        statistic: str,
        *,
        portfolio_id: str | None = None,
        entity_type: str | None = None,
        entity_id: str | None = None,
        severities: list[str] | None = None,
        type_severities: list[str] | None = None,
        issue_types: list[str] | None = None,
        impacts: list[str] | None = None,
        name_contains: str | None = None,
        trend_since: str | None = None,
        page_index: int | None = None,
        page_size: int | None = None,
    ) -> Response:
        """Get project issue resolution.

        :param statistic: The project issue resolution statistic to return.
        :param portfolio_id: Legacy portfolio ID. Either portfolioId or both entityType and entityId must be provided, but not both forms.
        :param entity_type: Type of the selection whose projects are returned as a flattened list. Must be provided together with entityId and cannot be combined with portfolioId.
        :param entity_id: Portfolio ID or application branch ID, according to entityType. Must be provided together with entityType and cannot be combined with portfolioId.
        :param severities: Limit results to issues with specific impact severities (comma-separated).
        :param type_severities: Limit results to issues with specific stored issue severities (comma-separated).
        :param issue_types: Limit results to issues with specific types (comma-separated).
        :param impacts: Limit results to issues with specific impacts (comma-separated). An impact is a combination of software quality and severity.
        :param name_contains: Search query for project names, case insensitive
        :param trend_since: Date used as the trend comparison point.
        :param page_index: Index of the page to fetch
        :param page_size: Number of projects to return. A value of 0 returns pagination only.
        """
        fields = {
            "statistic": statistic,
            "portfolioId": portfolio_id,
            "entityType": entity_type,
            "entityId": entity_id,
            "severities": severities,
            "typeSeverities": type_severities,
            "issueTypes": issue_types,
            "impacts": impacts,
            "nameContains": name_contains,
            "trendSince": trend_since,
            "pageIndex": page_index,
            "pageSize": page_size,
        }
        params = {
            key: value
            for key, value in fields.items()
            if value is not None and value != ""
        }
        return self.client._get(
            "api/v2/history/project-issue-resolution", params=params
        )

    def get_project_issue_counts(
        self,
        *,
        portfolio_id: str | None = None,
        entity_type: str | None = None,
        entity_id: str | None = None,
        rule_keys: list[str] | None = None,
        severities: list[str] | None = None,
        type_severities: list[str] | None = None,
        issue_types: list[str] | None = None,
        statuses: list[str] | None = None,
        impacts: list[str] | None = None,
        name_contains: str | None = None,
        reference_date: str | None = None,
        page_index: int | None = None,
        page_size: int | None = None,
        sort: list[str] | None = None,
        require_issues: bool | None = None,
    ) -> Response:
        """Get project issue counts.

        :param portfolio_id: Legacy portfolio ID. Either portfolioId or both entityType and entityId must be provided, but not both forms.
        :param entity_type: Type of the selection whose projects are returned as a flattened list. Must be provided together with entityId and cannot be combined with portfolioId.
        :param entity_id: Portfolio ID or application branch ID, according to entityType. Must be provided together with entityType and cannot be combined with portfolioId.
        :param rule_keys: Comma separated list of ruleKeys
        :param severities: Limit results to issues with specific impact severities (comma-separated).
        :param type_severities: Limit results to issues with specific stored issue severities (comma-separated).
        :param issue_types: Limit results to issues with specific types (comma-separated).
        :param statuses: Limit results to issues with specific statuses (comma-separated).
        :param impacts: Limit results to issues with specific impacts (comma-separated). An impact is a combination of software quality and severity.
        :param name_contains: Search query for project names, case insensitive
        :param reference_date: The date from which to return reference measure values for computing trends. If omitted, reference values will not be returned in the response.
        :param page_index: Index of the page to fetch
        :param page_size: Size of the page to fetch.
        :param sort: Defines the sort order of project issue counts. The value is a comma-separated list of fields to sort by. Each field is prefixed with '+' (URL encoded) for ascending or '-' for descending. Valid sort fields are 'issueCount' and 'projectName'. Sorting is done in lexicographical order, i.e. subsequent sort fields are used as tie breakers.
        :param require_issues: Only return projects with an issue count greater than 0.
        """
        fields = {
            "portfolioId": portfolio_id,
            "entityType": entity_type,
            "entityId": entity_id,
            "ruleKeys": rule_keys,
            "severities": severities,
            "typeSeverities": type_severities,
            "issueTypes": issue_types,
            "statuses": statuses,
            "impacts": impacts,
            "nameContains": name_contains,
            "referenceDate": reference_date,
            "pageIndex": page_index,
            "pageSize": page_size,
            "sort": sort,
            "requireIssues": require_issues,
        }
        params = {
            key: value
            for key, value in fields.items()
            if value is not None and value != ""
        }
        return self.client._get("api/v2/history/project-issue-counts", params=params)

    def get_measures_history(
        self,
        entity_type: str,
        entity_id: str,
        metric_keys: list[str],
        start_date: str,
        *,
        end_date: str | None = None,
    ) -> Response:
        """Get measures history.

        :param entity_type: Type of entity to retrieve measures history for
        :param entity_id: UUID of the entity
        :param metric_keys: Comma-separated list of at least one supported metric key to filter by.
        :param start_date: Inclusive start of the date range (ISO-8601)
        :param end_date: Inclusive end of the date range (ISO-8601). Defaults to current date.
        """
        fields = {
            "entityType": entity_type,
            "entityId": entity_id,
            "metricKeys": metric_keys,
            "startDate": start_date,
            "endDate": end_date,
        }
        params = {
            key: value
            for key, value in fields.items()
            if value is not None and value != ""
        }
        return self.client._get("api/v2/history/measures-history", params=params)

    def get_issue_resolution_history(
        self,
        entity_id: str,
        entity_type: str,
        statistic: str,
        start_date: str,
        *,
        end_date: str | None = None,
        impacts: list[str] | None = None,
        issue_types: list[str] | None = None,
        severities: list[str] | None = None,
        type_severities: list[str] | None = None,
        slice_by: str | None = None,
    ) -> Response:
        """Provides issue resolution history data for an entity.

        :param entity_id: The ID of the entity to retrieve issue resolution history for.
        :param entity_type: The entity's type.
        :param statistic: The issue resolution statistic to return.
        :param start_date: The inclusive start of the history range in ISO 8601 format.
        :param end_date: The inclusive end of the history range. Defaults to the current date.
        :param impacts: Limit results to issues with specific impacts (comma-separated). An impact is a combination of software quality and severity.
        :param issue_types: Limit results to issues with specific types (comma-separated).
        :param severities: Limit results to issues with specific impact severities (comma-separated).
        :param type_severities: Limit results to issues with specific stored issue severities (comma-separated).
        :param slice_by: Optionally group issue resolution metrics by a dimension.
        """
        fields = {
            "entityId": entity_id,
            "entityType": entity_type,
            "statistic": statistic,
            "startDate": start_date,
            "endDate": end_date,
            "impacts": impacts,
            "issueTypes": issue_types,
            "severities": severities,
            "typeSeverities": type_severities,
            "sliceBy": slice_by,
        }
        params = {
            key: value
            for key, value in fields.items()
            if value is not None and value != ""
        }
        return self.client._get(
            "api/v2/history/issue-resolution-history", params=params
        )

    def get_issue_density_history(
        self,
        entity_id: str,
        entity_type: str,
        start_date: str,
        *,
        end_date: str | None = None,
        impacts: list[str] | None = None,
        issue_types: list[str] | None = None,
        rule_keys: list[str] | None = None,
        severities: list[str] | None = None,
        type_severities: list[str] | None = None,
        slice_by: str | None = None,
        statuses: list[str] | None = None,
    ) -> Response:
        """Provides issue density history data for an entity.

        :param entity_id: The ID of the entity to retrieve issue density history for.
        :param entity_type: The entity's type.
        :param start_date: The date and time to begin returning issue density history in ISO 8601 format (inclusive). The start date may not be more than 1 year in the past.
        :param end_date: The date and time to stop returning issue density history in ISO 8601 format (inclusive). If not specified, the current date and time at UTC offset 0 will be used.
        :param impacts: Limit results to issues with specific impacts (comma-separated). An impact is a combination of software quality and severity.
        :param issue_types: Limit results to issues with specific types (comma-separated).
        :param rule_keys: Comma separated list of ruleKeys
        :param severities: Limit results to issues with specific impact severities (comma-separated).
        :param type_severities: Limit results to issues with specific stored issue severities (comma-separated).
        :param slice_by: Optionally group issue counts by a specific dimension. If not provided, issue counts will contain a single distribution with the count of all issues.
        :param statuses: Limit results to issues with specific statuses (comma-separated).
        """
        fields = {
            "entityId": entity_id,
            "entityType": entity_type,
            "startDate": start_date,
            "endDate": end_date,
            "impacts": impacts,
            "issueTypes": issue_types,
            "ruleKeys": rule_keys,
            "severities": severities,
            "typeSeverities": type_severities,
            "sliceBy": slice_by,
            "statuses": statuses,
        }
        params = {
            key: value
            for key, value in fields.items()
            if value is not None and value != ""
        }
        return self.client._get("api/v2/history/issue-density-history", params=params)

    def get_issue_count_history(
        self,
        entity_id: str,
        entity_type: str,
        start_date: str,
        *,
        end_date: str | None = None,
        impacts: list[str] | None = None,
        issue_types: list[str] | None = None,
        rule_keys: list[str] | None = None,
        severities: list[str] | None = None,
        type_severities: list[str] | None = None,
        slice_by: str | None = None,
        statuses: list[str] | None = None,
    ) -> Response:
        """Provides issue count history data for an entity.

        :param entity_id: The ID of the entity to retrieve issue count history for.
        :param entity_type: The entity's type.
        :param start_date: The date and time to begin returning issue count history in ISO 8601 format (inclusive). The start date may not be more than 1 year in the past.
        :param end_date: The date and time to stop returning issue count history in ISO 8601 format (inclusive). If not specified, the current date and time at UTC offset 0 will be used.
        :param impacts: Limit results to issues with specific impacts (comma-separated). An impact is a combination of software quality and severity.
        :param issue_types: Limit results to issues with specific types (comma-separated).
        :param rule_keys: Comma separated list of ruleKeys
        :param severities: Limit results to issues with specific impact severities (comma-separated).
        :param type_severities: Limit results to issues with specific stored issue severities (comma-separated).
        :param slice_by: Optionally group issue counts by a specific dimension. If not provided, issue counts will contain a single distribution with the count of all issues.
        :param statuses: Limit results to issues with specific statuses (comma-separated).
        """
        fields = {
            "entityId": entity_id,
            "entityType": entity_type,
            "startDate": start_date,
            "endDate": end_date,
            "impacts": impacts,
            "issueTypes": issue_types,
            "ruleKeys": rule_keys,
            "severities": severities,
            "typeSeverities": type_severities,
            "sliceBy": slice_by,
            "statuses": statuses,
        }
        params = {
            key: value
            for key, value in fields.items()
            if value is not None and value != ""
        }
        return self.client._get("api/v2/history/issue-count-history", params=params)
