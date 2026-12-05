"""Operations advertised by an individual SonarQube installation."""

from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Any
from urllib.parse import quote

from requests import Response

if TYPE_CHECKING:
    from .client import SonarQubeClient


@dataclass(frozen=True)
class ApiOperation:
    """A catalog entry bound to the client that discovered it."""

    method: str
    path: str
    definition: dict[str, Any] = field(repr=False)
    _client: SonarQubeClient = field(repr=False, compare=False)
    _v2: bool = field(repr=False)

    def call(
        self, *, path_params: Mapping[str, str] | None = None, **options: Any
    ) -> Response:
        """Call this operation using Requests options and named path parameters.

        :param path_params: Values for all placeholders in the published path.
        :param options: Query or V1 form parameters, JSON, files, headers or streaming options.
        """
        values = path_params or {}
        required = set(re.findall(r"{([^{}]+)}", self.path))
        if set(values) != required:
            raise ValueError(
                f"Expected path parameters {sorted(required)}, received {sorted(values)}"
            )
        path = re.sub(
            r"{([^{}]+)}",
            lambda match: quote(values[match.group(1)], safe=""),
            self.path,
        )
        if (
            not self._v2
            and self.method == "POST"
            and "params" in options
            and "data" not in options
        ):
            options["data"] = options.pop("params")
        if self._v2 and "json" in options:
            content = self.definition.get("requestBody", {}).get("content", {})
            if len(content) == 1:
                headers = dict(options.get("headers") or {})
                if not any(key.lower() == "content-type" for key in headers):
                    headers["Content-Type"] = next(iter(content))
                options["headers"] = headers
        return self._client.request(self.method, path, **options)


def discover_operations(
    client: SonarQubeClient, *, include_internal: bool, include_v2: bool
) -> dict[tuple[str, str], ApiOperation]:
    """Read the authenticated server catalogs and index operations by verb and path."""
    response = client.web_services.list_web_services(include_internals=include_internal)
    response.raise_for_status()
    operations = {}
    for service in response.json()["webServices"]:
        for action in service["actions"]:
            if not include_internal and (
                service.get("internal") or action.get("internal")
            ):
                continue
            method = "POST" if action.get("post") else "GET"
            path = service["path"].strip("/") + "/" + action["key"]
            operations[method, path] = ApiOperation(method, path, action, client, False)
    if include_v2:
        response = client.web_services.openapi()
        response.raise_for_status()
        for route, actions in response.json()["paths"].items():
            path = route.strip("/")
            if not path.startswith("api/v2/"):
                path = "api/v2/" + path
            for verb, operation in actions.items():
                method = verb.upper()
                if method not in {
                    "GET",
                    "POST",
                    "PUT",
                    "PATCH",
                    "DELETE",
                    "HEAD",
                    "OPTIONS",
                    "TRACE",
                }:
                    continue
                if (
                    not include_internal
                    and str(operation.get("x-sonar-internal")).lower() == "true"
                ):
                    continue
                operations[method, path] = ApiOperation(
                    method, path, operation, client, True
                )
    return operations
