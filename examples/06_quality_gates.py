from _client import connect, required

with connect() as sonar:
    response = sonar.quality_gates.get_project_quality_gate_status(
        projectKey=required("SONAR_PROJECT_KEY")
    )
    response.raise_for_status()
    gate = response.json()["projectStatus"]
    print(f"Quality gate status: {gate['status']}")
    for condition in gate["conditions"]:
        print(
            f"{condition['metricKey']}  {condition['status']}  {condition.get('actualValue', 'unavailable')}"
        )
