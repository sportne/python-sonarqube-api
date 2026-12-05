from _client import connect

with connect() as sonar:
    response = sonar.users_v2.search_users(active=True, pageSize=50)
    response.raise_for_status()
    for user in response.json()["users"]:
        print(f"{user['login']}  {user['name']}")
