from _client import connect, required

with connect() as sonar:
    response = sonar.issues.search_issues(
        components=required("SONAR_PROJECT_KEY"), issueStatuses="OPEN"
    )
    response.raise_for_status()
    issues = response.json()
    print(f"{issues['paging']['total']} open issues")
    for issue in issues["issues"]:
        print(f"{issue['component']}  {issue['message']}")
