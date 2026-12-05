from typing import Any, Self
from urllib.parse import urlsplit

import requests

from .agentic_v2 import SonarQubeAgenticV2
from .alm_integrations import SonarQubeAlmIntegrations
from .alm_settings import SonarQubeAlmSettings
from .analysis_cache import SonarQubeAnalysisCache
from .analysis_v2 import SonarQubeAnalysisV2
from .applications import SonarQubeApplications
from .audit_logs import SonarQubeAuditLogs
from .authentication import SonarQubeAuthentication
from .authorizations_v2 import SonarQubeAuthorizationsV2
from .catalog import ApiOperation, discover_operations
from .ce import SonarQubeCe
from .clean_code_policy_v2 import SonarQubeCleanCodePolicyV2
from .components import SonarQubeComponents
from .components_v2 import SonarQubeComponentsV2
from .dashboards_v2 import SonarQubeDashboardsV2
from .dop_translation_v2 import SonarQubeDopTranslationV2
from .duplications import SonarQubeDuplications
from .editions import SonarQubeEditions
from .favorites import SonarQubeFavorites
from .fix_suggestions_v2 import SonarQubeFixSuggestionsV2
from .governance_reports import SonarQubeGovernanceReports
from .history_v2 import SonarQubeHistoryV2
from .hotspots import SonarQubeHotspots
from .issues import SonarQubeIssues
from .languages import SonarQubeLanguages
from .marketplace_v2 import SonarQubeMarketplaceV2
from .measures import SonarQubeMeasures
from .metrics import SonarQubeMetrics
from .monitoring import SonarQubeMonitoring
from .new_code_periods import SonarQubeNewCodePeriods
from .notifications import SonarQubeNotifications
from .onboarding_v2 import SonarQubeOnboardingV2
from .permissions import SonarQubePermissions
from .plugins import SonarQubePlugins
from .project_analyses import SonarQubeProjectAnalyses
from .project_badges import SonarQubeProjectBadges
from .project_branches import SonarQubeProjectBranches
from .project_dump import SonarQubeProjectDump
from .project_links import SonarQubeProjectLinks
from .project_pull_requests import SonarQubeProjectPullRequests
from .project_tags import SonarQubeProjectTags
from .projects import SonarQubeProjects
from .quality_gates import SonarQubeQualityGates
from .quality_profiles import SonarQubeQualityProfiles
from .regulatory_reports import SonarQubeRegulatoryReports
from .rules import SonarQubeRules
from .sca_v2 import SonarQubeScaV2
from .security_reports import SonarQubeSecurityReports
from .server import SonarQubeServer
from .settings import SonarQubeSettings
from .sources import SonarQubeSources
from .system import SonarQubeSystem
from .system_v2 import SonarQubeSystemV2
from .user_tokens import SonarQubeUserTokens
from .users import SonarQubeUsers
from .users_v2 import SonarQubeUsersV2
from .views import SonarQubeViews
from .web_services import SonarQubeWebServices
from .webhooks import SonarQubeWebhooks


class SonarQubeClient:
    def __init__(
        self,
        host=None,
        token=None,
        user=None,
        password=None,
        token_auth="bearer",
        *,
        timeout=None,
    ):
        """
        Create a SonarQube API client.
        :param host: SonarQube host, eg. http://localhost:9000
        :param token: SonarQube user token
        :param user: SonarQube user
        :param password: SonarQube password
        :param timeout: Default request timeout in seconds or a (connect, read) pair.
        :param token_auth: Token authentication scheme: bearer (default) or basic
        """
        self.host = host.rstrip("/") if host else host
        self.timeout = timeout
        self.token = token
        self.user = user
        self.password = password

        # Configure authentication
        self.session = requests.Session()
        if self.token:
            if token_auth == "bearer":
                self.session.headers["Authorization"] = f"Bearer {self.token}"
            elif token_auth == "basic":
                self.session.auth = (self.token, "")
            else:
                raise ValueError("token_auth must be 'bearer' or 'basic'")
        elif self.user and self.password:
            self.session.auth = (self.user, self.password)

        # Attach API endpoints
        self.security_reports = SonarQubeSecurityReports(self)
        self.regulatory_reports = SonarQubeRegulatoryReports(self)
        self.governance_reports = SonarQubeGovernanceReports(self)
        self.agentic_v2 = SonarQubeAgenticV2(self)
        self.components_v2 = SonarQubeComponentsV2(self)
        self.dashboards_v2 = SonarQubeDashboardsV2(self)
        self.history_v2 = SonarQubeHistoryV2(self)
        self.onboarding_v2 = SonarQubeOnboardingV2(self)
        self.marketplace_v2 = SonarQubeMarketplaceV2(self)
        self.authentication = SonarQubeAuthentication(self)
        self.applications = SonarQubeApplications(self)
        self.ce = SonarQubeCe(self)
        self.components = SonarQubeComponents(self)
        self.duplications = SonarQubeDuplications(self)
        self.editions = SonarQubeEditions(self)
        self.favorites = SonarQubeFavorites(self)
        self.hotspots = SonarQubeHotspots(self)
        self.issues = SonarQubeIssues(self)
        self.languages = SonarQubeLanguages(self)
        self.measures = SonarQubeMeasures(self)
        self.metrics = SonarQubeMetrics(self)
        self.monitoring = SonarQubeMonitoring(self)
        self.new_code_periods = SonarQubeNewCodePeriods(self)
        self.notifications = SonarQubeNotifications(self)
        self.permissions = SonarQubePermissions(self)
        self.plugins = SonarQubePlugins(self)
        self.project_analyses = SonarQubeProjectAnalyses(self)
        self.project_badges = SonarQubeProjectBadges(self)
        self.project_branches = SonarQubeProjectBranches(self)
        self.project_dump = SonarQubeProjectDump(self)
        self.project_links = SonarQubeProjectLinks(self)
        self.project_pull_requests = SonarQubeProjectPullRequests(self)
        self.project_tags = SonarQubeProjectTags(self)
        self.projects = SonarQubeProjects(self)
        self.quality_gates = SonarQubeQualityGates(self)
        self.quality_profiles = SonarQubeQualityProfiles(self)
        self.rules = SonarQubeRules(self)
        self.sources = SonarQubeSources(self)
        self.system = SonarQubeSystem(self)
        self.users = SonarQubeUsers(self)
        self.views = SonarQubeViews(self)
        self.webhooks = SonarQubeWebhooks(self)
        self.web_services = SonarQubeWebServices(self)
        self.users_v2 = SonarQubeUsersV2(self)
        self.fix_suggestions_v2 = SonarQubeFixSuggestionsV2(self)
        self.dop_translation_v2 = SonarQubeDopTranslationV2(self)
        self.clean_code_policy_v2 = SonarQubeCleanCodePolicyV2(self)
        self.authorizations_v2 = SonarQubeAuthorizationsV2(self)
        self.system_v2 = SonarQubeSystemV2(self)
        self.sca_v2 = SonarQubeScaV2(self)
        self.analysis_v2 = SonarQubeAnalysisV2(self)
        self.alm_integrations = SonarQubeAlmIntegrations(self)
        self.alm_settings = SonarQubeAlmSettings(self)
        self.analysis_cache = SonarQubeAnalysisCache(self)
        self.audit_logs = SonarQubeAuditLogs(self)
        self.server = SonarQubeServer(self)
        self.settings = SonarQubeSettings(self)
        self.user_tokens = SonarQubeUserTokens(self)

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *exc_info) -> None:
        self.close()

    def discover(
        self, *, include_internal: bool = False, include_v2: bool = True
    ) -> dict[tuple[str, str], ApiOperation]:
        """Index this server's operations by (HTTP method, server-relative path).

        :param include_internal: Include operations flagged internal by SonarQube.
        :param include_v2: Read the V2 OpenAPI document as well as the V1 catalog.
        """
        return discover_operations(
            self, include_internal=include_internal, include_v2=include_v2
        )

    def close(self) -> None:
        """Release pooled connections owned by this client."""
        self.session.close()

    def request(self, method: str, endpoint: str, **kwargs: Any) -> requests.Response:
        """Call a server-relative operation with normal Requests options.

        :param method: HTTP method from your server's API reference.
        :param endpoint: Relative endpoint, such as api/issues/search.
        :param kwargs: Query parameters, form data, JSON, headers or streaming options.
        """
        parts = urlsplit(endpoint)
        if parts.netloc or parts.scheme or endpoint.startswith("//"):
            raise ValueError("Expected a server-relative endpoint")
        return self.session.request(
            method, f"{self.host}/{endpoint.lstrip('/')}", **self._options(kwargs)
        )

    def _options(self, options):
        # SonarQube accepts lowercase boolean literals in query and form fields.
        for field in ("params", "data"):
            values = options.get(field)
            if isinstance(values, dict):
                options[field] = {
                    key: str(value).lower() if isinstance(value, bool) else value
                    for key, value in values.items()
                }
        if self.timeout is not None:
            options.setdefault("timeout", self.timeout)
        return options

    def _put(self, endpoint: str, **kwargs: Any) -> requests.Response:
        return self.request("PUT", endpoint, **kwargs)

    def _get(self, endpoint: str, **kwargs: Any) -> requests.Response:
        """
        Send a GET request to the SonarQube API.
        """
        return self.session.get(f"{self.host}/{endpoint}", **self._options(kwargs))

    def _post(self, endpoint: str, **kwargs: Any) -> requests.Response:
        """
        Send a POST request to the SonarQube API.
        """
        if (
            not endpoint.startswith("api/v2/")
            and "params" in kwargs
            and "data" not in kwargs
        ):
            kwargs["data"] = kwargs.pop("params")
        return self.session.post(f"{self.host}/{endpoint}", **self._options(kwargs))

    def _patch(self, endpoint: str, **kwargs: Any) -> requests.Response:
        """
        Send a PATCH request to the SonarQube API.
        """
        return self.session.patch(f"{self.host}/{endpoint}", **self._options(kwargs))

    def _delete(self, endpoint: str, **kwargs: Any) -> requests.Response:
        """
        Send a DELETE request to the SonarQube API.
        """
        return self.session.delete(f"{self.host}/{endpoint}", **self._options(kwargs))
