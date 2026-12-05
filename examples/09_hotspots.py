from _client import connect, required

with connect() as sonar:
    response = sonar.hotspots.search_hotspots(project=required("SONAR_PROJECT_KEY"))
    response.raise_for_status()
    for hotspot in response.json()["hotspots"]:
        print(f"{hotspot['key']}  {hotspot['status']}  {hotspot['message']}")
