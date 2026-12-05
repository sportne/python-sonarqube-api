class SonarQubeProjectDump:
    def __init__(self, client):
        self.client = client

    def export_project_dump(self, project=None, projectKey=None, *, key=None):
        """
        Triggers project dump so that the project can be imported to another SonarQube server.
        :param project: Project key
        :param projectKey: Project key (optional)
        :param key: Server parameter key.
        """
        params = {"project": project}
        if projectKey:
            params["projectKey"] = projectKey
        params.update({"key": key})
        params = {
            key: value
            for key, value in params.items()
            if value is not None and value != ""
        }
        return self.client._post("api/project_dump/export", params=params)

    def import_project_dump(
        self, file=None, project=None, projectKey=None, *, key=None
    ):
        """
        Triggers the import of a project dump.
        :param file: Optional local file for legacy multipart imports.
        :param key: Destination project key for a dump staged on the server.
        :param project: Project key (optional)
        :param projectKey: Project key (optional)
        """
        if key is not None:
            if file is not None or project is not None or projectKey is not None:
                raise ValueError("Use key alone for a server-staged import")
            return self.client._post("api/project_dump/import", params={"key": key})
        if file is None:
            raise ValueError("Provide the project key or a legacy dump file")
        params = {}
        if project:
            params["project"] = project
        if projectKey:
            params["projectKey"] = projectKey
        with open(file, "rb") as f:
            files = {"file": f}
            return self.client._post(
                "api/project_dump/import", params=params, files=files
            )

    def get_project_dump_status(
        self, project=None, projectKey=None, id=None, *, key=None
    ):
        """
        Provide the import and export status of a project.
        :param project: Project key (optional)
        :param projectKey: Project key (optional)
        :param id: Project id (optional)
        :param key: Server parameter key.
        """
        params = {}
        if project:
            params["project"] = project
        if projectKey:
            params["projectKey"] = projectKey
        if id:
            params["id"] = id
        params.update({"key": key})
        params = {
            key: value
            for key, value in params.items()
            if value is not None and value != ""
        }
        return self.client._get("api/project_dump/status", params=params)
