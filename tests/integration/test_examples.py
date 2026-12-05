import os
import subprocess
import sys
import uuid
from pathlib import Path


def test_read_only_examples(sonarqube_client):
    name = "examples-" + uuid.uuid4().hex
    response = sonarqube_client.user_tokens.generate(name=name)
    response.raise_for_status()
    try:
        env = {
            **os.environ,
            "SONAR_HOST_URL": sonarqube_client.host,
            "SONAR_TOKEN": response.json()["token"],
            "SONAR_PROJECT_KEY": "python-sonarqube-api-test",
        }
        for script in sorted(Path("examples").glob("[0-9]*.py")):
            subprocess.run(
                [sys.executable, str(script)], env=env, check=True, timeout=60
            )
    finally:
        sonarqube_client.user_tokens.revoke(name=name).raise_for_status()
