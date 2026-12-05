import os

from _client import connect

with connect() as sonar:
    for project in sonar.projects.iter_projects(q=os.getenv("SONAR_PROJECT_QUERY")):
        print(f"{project['key']}  {project['name']}")
