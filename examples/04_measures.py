import os

from _client import connect, required

with connect() as sonar:
    components = [required("SONAR_PROJECT_KEY")]
    if file_key := os.getenv("SONAR_FILE_KEY"):
        components.append(file_key)
    for key in components:
        response = sonar.measures.get_measures_component(
            component=key,
            metricKeys="coverage,bugs,vulnerabilities,code_smells,duplicated_lines_density,ncloc",
        )
        response.raise_for_status()
        component = response.json()["component"]
        print(component["name"])
        for measure in component["measures"]:
            print(f"  {measure['metric']}  {measure.get('value', 'unavailable')}")
