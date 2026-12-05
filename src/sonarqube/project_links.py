from ._params import web_params


class SonarQubeProjectLinks:
    def __init__(self, client):
        self.client = client

    def create_project_link(
        self, projectId=None, name=None, url=None, *, project_key=None
    ):
        """
        Create a new project link.
        :param projectId: Project Id
        :param name: Link name
        :param url: Link url
        :param project_key: Project key.
        """
        if name is None or url is None:
            raise TypeError("name and url required")
        params = web_params(
            projectId=projectId, name=name, url=url, projectKey=project_key
        )
        return self.client._post("api/project_links/create", params=params)

    def delete_project_link(self, id):
        """
        Delete existing project link.
        :param id: Link ID
        """
        params = {"id": id}
        return self.client._post("api/project_links/delete", params=params)

    def search_project_links(self, projectId=None, *, project_key=None):
        """
        List links of a project.
        :param projectId: Project Id
        :param project_key: Project Key.
        """
        params = web_params(projectId=projectId, projectKey=project_key)
        return self.client._get("api/project_links/search", params=params)
