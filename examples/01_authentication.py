from _client import connect

with connect() as sonar:
    if not sonar.authentication.is_authenticated():
        raise SystemExit("Authentication failed. Check SONAR_HOST_URL and SONAR_TOKEN.")
    print("Successfully authenticated with SonarQube.")
