# Project Move

Use `client.project_dump.export_project_dump(key="payments")` on the source server and inspect `get_project_dump_status(key="payments")` to follow progress. An administrator transfers the resulting ZIP to the target server's `data/governance/project_dumps/import/` directory and provisions the same project key there. Then call `client.project_dump.import_project_dump(key="payments")` on the target. Import requires Enterprise Edition or above. Each method returns a Requests response.

The `file=` argument remains available for installations with a legacy multipart import contract. Consult the target endpoint documentation before using that mode. [SonarSource Project Move guide](https://docs.sonarsource.com/sonarqube-server/project-administration/project-move)
