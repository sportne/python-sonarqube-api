"""Scanner-backed tests against a disposable Community Build server."""

import os
import subprocess
import sys
import time
import uuid
from contextlib import ExitStack
from pathlib import Path

import pytest
import requests

from sonarqube import SonarQube


@pytest.fixture(scope="session")
def api_auth():
    return (
        os.environ.get("SONARQUBE_USER", "admin"),
        os.environ.get("SONARQUBE_PASSWORD", "admin"),
    )


@pytest.fixture(scope="session")
def sonarqube_server(api_auth):
    external = os.environ.get("SONARQUBE_TEST_HOST")
    base_url = (external or "http://localhost:9000").rstrip("/")
    with ExitStack() as cleanup:
        if not external:
            subprocess.run(["docker", "compose", "up", "-d"], check=True)
            cleanup.callback(subprocess.run, ["docker", "compose", "down"], check=True)
        client = cleanup.enter_context(
            SonarQube(base_url, user=api_auth[0], password=api_auth[1], timeout=10)
        )
        for _ in range(60):
            try:
                status = client.request("GET", "api/system/status")
                if status.ok and status.json().get("status") == "UP":
                    break
            except (requests.ConnectionError, requests.Timeout):
                pass
            time.sleep(5)
        else:
            pytest.fail("Community Build failed to start")

        subprocess.run(
            [
                sys.executable,
                "-m",
                "pytest",
                "--cov=src/sonarqube",
                "--cov-report=xml",
                "--ignore=tests/integration",
            ],
            check=True,
        )
        name = "integration-" + uuid.uuid4().hex
        response = client.user_tokens.generate(name=name)
        response.raise_for_status()
        cleanup.callback(client.user_tokens.revoke, name=name)
        environment = {**os.environ, "SONAR_TOKEN": response.json()["token"]}
        scanner = os.environ.get("SONARQUBE_TEST_SCANNER")
        command = (
            [scanner]
            if scanner
            else [
                "docker",
                "run",
                "--rm",
                "--net=host",
                "--env",
                "SONAR_TOKEN",
                "-v",
                f"{Path.cwd()}:/usr/src",
                "sonarsource/sonar-scanner-cli",
            ]
        )
        subprocess.run(
            [
                *command,
                "-Dsonar.projectKey=python-sonarqube-api-test",
                "-Dsonar.sources=src/sonarqube",
                "-Dsonar.python.coverage.reportPaths=coverage.xml",
                "-Dsonar.host.url=" + base_url,
            ],
            env=environment,
            check=True,
        )
        report = Path(".scannerwork/report-task.txt").read_text()
        task_id = dict(
            line.split("=", 1) for line in report.splitlines() if "=" in line
        )["ceTaskId"]
        for _ in range(90):
            task = client.request("GET", "api/ce/task", params={"id": task_id})
            task.raise_for_status()
            state = task.json()["task"]["status"]
            if state == "SUCCESS":
                break
            if state not in {"PENDING", "IN_PROGRESS"}:
                pytest.fail(f"Analysis task {task_id} ended with {state}")
            time.sleep(2)
        else:
            pytest.fail(f"Analysis task {task_id} timed out")
        yield base_url


@pytest.fixture
def sonarqube_client(sonarqube_server, api_auth):
    with SonarQube(
        sonarqube_server, user=api_auth[0], password=api_auth[1], timeout=30
    ) as client:
        yield client
