from ._params import web_params


class SonarQubeProjectTags:
    def __init__(self, client):
        self.client = client

    def search_project_tags(self, q=None, *, page=None, page_size=None):
        """
        Search tags
        :param q: Limit search to tags that contain the supplied string.
        :param page: Page number, starting at one.
        :param page_size: Maximum results per page.
        """
        params = web_params(p=page, ps=page_size)
        if q:
            params["q"] = q
        return self.client._get("api/project_tags/search", params=params)

    def set_project_tags(self, project, tags):
        """
        Set tags on a project.
        :param project: Project key
        :param tags: Comma-separated list of tags
        """
        params = {"project": project, "tags": tags}
        return self.client._post("api/project_tags/set", params=params)
