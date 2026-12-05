from _client import connect

with connect() as sonar:
    response = sonar.rules.search_rules(languages="py")
    response.raise_for_status()
    for rule in response.json()["rules"]:
        print(f"{rule['key']}  {rule['name']}")
