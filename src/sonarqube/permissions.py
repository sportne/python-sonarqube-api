from ._params import web_params


class SonarQubePermissions:
    def __init__(self, client):
        self.client = client

    def add_group_permission(
        self, group_name, permission, project_id=None, project_key=None
    ):
        """
        Add a permission to a group.
        :param group_name: Group name
        :param permission: Permission
        :param project_id: Project ID
        :param project_key: Project key
        """
        params = {"groupName": group_name, "permission": permission}
        if project_id is not None and project_id != "":
            params["projectId"] = project_id
        if project_key is not None and project_key != "":
            params["projectKey"] = project_key
        return self.client._post("api/permissions/add_group", params=params)

    def add_group_to_permission_template(
        self, template_name=None, group_name=None, permission=None, *, template_id=None
    ):
        """
        Add a group to a permission template.
        :param template_name: Template name
        :param group_name: Group name
        :param permission: Permission
        :param template_id: Template ID as an alternative to template_name.
        """
        if group_name is None or permission is None:
            raise TypeError("group_name and permission required")
        params = web_params(
            templateName=template_name,
            groupName=group_name,
            permission=permission,
            templateId=template_id,
        )
        return self.client._post("api/permissions/add_group_to_template", params=params)

    def add_project_creator_to_permission_template(
        self, template_name=None, permission=None, *, template_id=None
    ):
        """
        Add a project creator to a permission template.
        :param template_name: Template name
        :param permission: Permission
        :param template_id: Template ID as an alternative to template_name.
        """
        if permission is None:
            raise TypeError("permission required")
        params = web_params(
            templateName=template_name, permission=permission, templateId=template_id
        )
        return self.client._post(
            "api/permissions/add_project_creator_to_template", params=params
        )

    def add_user_permission(self, login, permission, project_id=None, project_key=None):
        """
        Add permission to a user.
        :param login: User login
        :param permission: Permission
        :param project_id: Project ID
        :param project_key: Project key
        """
        params = {"login": login, "permission": permission}
        if project_id is not None and project_id != "":
            params["projectId"] = project_id
        if project_key is not None and project_key != "":
            params["projectKey"] = project_key
        return self.client._post("api/permissions/add_user", params=params)

    def add_user_to_permission_template(
        self, template_name=None, login=None, permission=None, *, template_id=None
    ):
        """
        Add a user to a permission template.
        :param template_name: Template name
        :param login: User login
        :param permission: Permission
        :param template_id: Template ID as an alternative to template_name.
        """
        if login is None or permission is None:
            raise TypeError("login and permission required")
        params = web_params(
            templateName=template_name,
            login=login,
            permission=permission,
            templateId=template_id,
        )
        return self.client._post("api/permissions/add_user_to_template", params=params)

    def apply_permission_template_to_project(
        self, template_name=None, project_key=None, *, project_id=None, template_id=None
    ):
        """
        Apply a permission template to one project.
        :param template_name: Template name
        :param project_key: Project key
        :param project_id: Project id.
        :param template_id: Template ID as an alternative to template_name.
        """
        params = web_params(
            templateName=template_name,
            projectKey=project_key,
            projectId=project_id,
            templateId=template_id,
        )
        return self.client._post("api/permissions/apply_template", params=params)

    def bulk_apply_permission_template(
        self, template_name=None, *, template_id=None, **kwargs
    ):
        """
        Apply a permission template to several components.
        :param template_name: Template name
        :param kwargs: Additional parameters
        """
        params = web_params(templateName=template_name, templateId=template_id)
        params.update(kwargs)
        return self.client._post("api/permissions/bulk_apply_template", params=params)

    def create_permission_template(self, name, **kwargs):
        """
        Create a permission template.
        :param name: Template name
        :param kwargs: Additional parameters
        """
        params = {"name": name}
        params.update(kwargs)
        return self.client._post("api/permissions/create_template", params=params)

    def delete_permission_template(self, template_name=None, *, template_id=None):
        """
        Delete a permission template.
        :param template_name: Template name
        :param template_id: Template ID as an alternative to template_name.
        """
        params = web_params(templateName=template_name, templateId=template_id)
        return self.client._post("api/permissions/delete_template", params=params)

    def get_permission_groups(self, **kwargs):
        """
        Lists the groups with their permissions.
        :param kwargs: Additional parameters
        """
        return self.client._get("api/permissions/groups", params=kwargs)

    def remove_group_permission(
        self, group_name, permission, project_id=None, project_key=None
    ):
        """
        Remove a permission from a group.
        :param group_name: Group name
        :param permission: Permission
        :param project_id: Project ID
        :param project_key: Project key
        """
        params = {"groupName": group_name, "permission": permission}
        if project_id is not None and project_id != "":
            params["projectId"] = project_id
        if project_key is not None and project_key != "":
            params["projectKey"] = project_key
        return self.client._post("api/permissions/remove_group", params=params)

    def remove_group_from_permission_template(
        self, template_name=None, group_name=None, permission=None, *, template_id=None
    ):
        """
        Remove a group from a permission template.
        :param template_name: Template name
        :param group_name: Group name
        :param permission: Permission
        :param template_id: Template ID as an alternative to template_name.
        """
        if group_name is None or permission is None:
            raise TypeError("group_name and permission required")
        params = web_params(
            templateName=template_name,
            groupName=group_name,
            permission=permission,
            templateId=template_id,
        )
        return self.client._post(
            "api/permissions/remove_group_from_template", params=params
        )

    def remove_project_creator_from_permission_template(
        self, template_name=None, permission=None, *, template_id=None
    ):
        """
        Remove a project creator from a permission template.
        :param template_name: Template name
        :param permission: Permission
        :param template_id: Template ID as an alternative to template_name.
        """
        if permission is None:
            raise TypeError("permission required")
        params = web_params(
            templateName=template_name, permission=permission, templateId=template_id
        )
        return self.client._post(
            "api/permissions/remove_project_creator_from_template", params=params
        )

    def remove_user_permission(
        self, login, permission, project_id=None, project_key=None
    ):
        """
        Remove permission from a user.
        :param login: User login
        :param permission: Permission
        :param project_id: Project ID
        :param project_key: Project key
        """
        params = {"login": login, "permission": permission}
        if project_id is not None and project_id != "":
            params["projectId"] = project_id
        if project_key is not None and project_key != "":
            params["projectKey"] = project_key
        return self.client._post("api/permissions/remove_user", params=params)

    def remove_user_from_permission_template(
        self, template_name=None, login=None, permission=None, *, template_id=None
    ):
        """
        Remove a user from a permission template.
        :param template_name: Template name
        :param login: User login
        :param permission: Permission
        :param template_id: Template ID as an alternative to template_name.
        """
        if login is None or permission is None:
            raise TypeError("login and permission required")
        params = web_params(
            templateName=template_name,
            login=login,
            permission=permission,
            templateId=template_id,
        )
        return self.client._post(
            "api/permissions/remove_user_from_template", params=params
        )

    def search_permission_templates(self, q=None, *, page=None, page_size=None):
        """
        List permission templates.
        :param q: Query to filter templates
        :param page: Page number, starting at one.
        :param page_size: Maximum results per page.
        """
        params = web_params(p=page, ps=page_size)
        if q:
            params["q"] = q
        return self.client._get("api/permissions/search_templates", params=params)

    def set_default_permission_template(
        self, template_name=None, *, qualifier=None, template_id=None
    ):
        """
        Set a permission template as default.
        :param template_name: Template name
        :param qualifier: Component qualifier.
        :param template_id: Template ID as an alternative to template_name.
        """
        params = web_params(
            templateName=template_name, qualifier=qualifier, templateId=template_id
        )
        return self.client._post("api/permissions/set_default_template", params=params)

    def get_permission_template_groups(self, template_name, **kwargs):
        """
        Lists the groups with their permission on the chosen template.
        :param template_name: Template name
        :param kwargs: Additional parameters
        """
        params = {"templateName": template_name}
        params.update(kwargs)
        return self.client._get("api/permissions/template_groups", params=params)

    def get_permission_template_users(self, template_name, **kwargs):
        """
        Lists the users with their permission on the chosen template.
        :param template_name: Template name
        :param kwargs: Additional parameters
        """
        params = {"templateName": template_name}
        params.update(kwargs)
        return self.client._get("api/permissions/template_users", params=params)

    def update_permission_template(self, id, **kwargs):
        """
        Update a permission template.
        :param id: Template ID
        :param kwargs: Additional parameters
        """
        params = {"id": id}
        params.update(kwargs)
        return self.client._post("api/permissions/update_template", params=params)

    def get_permission_users(self, **kwargs):
        """
        Lists the users with their permissions.
        :param kwargs: Additional parameters
        """
        return self.client._get("api/permissions/users", params=kwargs)
