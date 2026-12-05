# SonarQube Python API client

Search projects, read analysis results and administer SonarQube from Python. The distribution name is `sportne-sonarqube`, and the Python import is `sonarqube`.

## Install and make a request

Install from this checkout in a fresh Python 3.11+ virtual environment. The PyPI name `python-sonarqube-api` belongs to a different project.

```sh
git clone https://github.com/sportne/python-sonarqube-api.git
cd python-sonarqube-api
python -m pip install .
```

Set `SONAR_HOST_URL` to your server URL, including any context path, and `SONAR_TOKEN` to a token with project browsing permission.

```python
import os

from sonarqube import SonarQube

with SonarQube(os.environ["SONAR_HOST_URL"], token=os.environ["SONAR_TOKEN"], timeout=30) as sonar:
    for project in sonar.projects.iter_projects(q="payments"):
        print(project["key"], project["name"])
```

Named operations return a Requests `Response`. Call `raise_for_status()` before reading `.json()`, `.text`, or `.content`. The iterator checks each response and fetches pages as needed. For streaming downloads, multipart uploads, or operations added by a plugin, use the same authenticated client directly.

```python
with SonarQube(os.environ["SONAR_HOST_URL"], token=os.environ["SONAR_TOKEN"], timeout=30) as sonar:
    response = sonar.request("GET", "api/measures/component",
                             params={"component": "payments", "metricKeys": "ncloc,coverage"})
    response.raise_for_status()
    print(response.json()["component"]["measures"])
```

Use `params=` for query strings, `data=` for V1 form fields, and `json=` for V2 JSON bodies. Discover your installation's operations with `web_services.list_web_services(include_internals=True)` and `web_services.openapi()`. For a callable catalog, use `operations = sonar.discover(include_internal=True)` inside the client context. Keys are pairs such as `("GET", "api/issues/search")`. Each entry exposes the server's original `.definition` and a `.call()` method. For example, `operations["GET", "api/issues/search"].call(params={"ps": 1})` requests one issue. Pass `path_params={"id": value}` for a path containing `{id}`. Discovery reads metadata on demand, so it also picks up installed plugins and edition-specific endpoints.

Run the read-only examples from the repository root, for example
`python examples/06_quality_gates.py`. The project examples also use
`SONAR_PROJECT_KEY`. Set `SONAR_FILE_KEY` to include a file in the measures
example, or `SONAR_PROJECT_QUERY` to filter project names. The user-management
example needs permission to list users.

## Features

A comprehensive checklist of all implemented features can be found in [FEATURES.md](FEATURES.md).

## Development

### Project Structure
```
.
├── .github
│   └── workflows
│       ├── ci.yaml
│       └── release.yaml
├── .gitignore
├── LICENSE
├── Makefile
├── pyproject.toml
├── README.md
├── src
│   ├── __init__.py
│   └── sonarqube
│       ├── __init__.py
│       ├── client.py
│       └── ...
├── tests
│   ├── __init__.py
│   ├── ...
│   └── integration
│       ├── ...
└── documentation
    ├── index.md
    └── ...
```

### Dev Workflow

The project uses a `Makefile` to simplify common development tasks.

#### Setup

To create a virtual environment and install development dependencies:

```bash
make setup-venv
make install-dev
```

#### Formatting

To auto-format the code with `black` and `isort`:

```bash
make format
```

#### Linting

To run `ruff` and `mypy` (static analysis):

```bash
make lint
make typecheck
```

#### Testing

To run the full unit test suite:

```bash
make test
```

To run tests with coverage reporting (minimum 80% threshold):

```bash
make coverage
```

Run the scanner-backed integration suite with Docker Compose.

```bash
make test-integration
```

The integration suite creates test projects and changes server settings. It starts a disposable Docker Compose server by default. To use an existing disposable server, set `SONARQUBE_TEST_HOST` to its URL. Set `SONARQUBE_TEST_SCANNER` to a local SonarScanner CLI executable to run the analysis without Docker.

#### API Coverage Audit

Python 3.11 or newer is required. Token clients use Bearer authentication by
default, following the current SonarQube API guidance. Set `token_auth="basic"`
when a legacy server requires the previous token-as-username scheme.

To compare local wrappers with a SonarQube server's Web API metadata:

```bash
.venv/bin/python scripts/audit_api_coverage.py --host http://localhost:9000
```

The online audit reads `api/webservices/list?include_internals=true` and `api/v2/api-docs` and classifies
upstream actions as public, internal, deprecated, or already implemented
locally. Add `--fail-on-public-missing` when you want the command to exit
non-zero for missing public, non-deprecated endpoints.

Use `--v1-only` for legacy servers. For an offline comparison, pass
`--metadata-file webservices.json --openapi-file v2-openapi.json`. It can also be used without `--host`
for an offline V2-only audit. The audit checks paths and HTTP methods; request
parameters, response contracts, and edition-specific behavior still require
integration checks. A passing unit suite is not a full API compatibility claim.

The `Server compatibility` workflow runs the scanner-backed integration suite against
each pinned Community Build. It publishes the server catalogs and coverage report,
and fails if a public, non-deprecated operation lacks a wrapper. See
[coverage by edition](documentation/edition-coverage.md) for the verified versions
and commercial contracts. See [DevOps settings](documentation/alm_settings.md)
for provider-specific examples.

## API Documentation

The SonarQube REST API documentation can be found here:
- [Official Web API guide](https://docs.sonarsource.com/sonarqube-server/extension-guide/web-api)

Open **Web API** or **Web API v2** from your target server's help menu for its
version- and edition-specific endpoint reference.

## Future Work

- Add more examples and use cases to the documentation.
