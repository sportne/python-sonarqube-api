from _client import connect

with connect() as sonar:
    response = sonar.quality_profiles.search_quality_profiles()
    response.raise_for_status()
    for profile in response.json()["profiles"]:
        print(f"{profile['language']}  {profile['key']}  {profile['name']}")
