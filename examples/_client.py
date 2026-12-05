"""Configuration shared by the runnable examples."""

import os

from sonarqube import SonarQube


def required(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise SystemExit(
            f"Set the {name} environment variable before running this example."
        )
    return value


def connect() -> SonarQube:
    host = os.getenv("SONAR_HOST_URL") or os.getenv(
        "SONAR_HOST", "http://localhost:9000"
    )
    return SonarQube(host, token=required("SONAR_TOKEN"), timeout=30)
