from ._params import web_params


class SonarQubeNotifications:
    def __init__(self, client):
        self.client = client

    def add_notification(self, login=None, type=None, channel=None, project=None):
        """
        Add a notification.
        :param login: User login
        :param type: Notification type
        :param channel: Channel
        :param project: Project key
        """
        if type is None:
            raise TypeError("notification type is required")
        params = web_params(login=login, type=type)
        if channel:
            params["channel"] = channel
        if project:
            params["project"] = project
        return self.client._post("api/notifications/add", params=params)

    def list_notifications(self, login=None, *, notification_filter=None):
        """
        List notifications.
        :param login: User login
        :param notification_filter: Notification category.
        """
        params = web_params(filter=notification_filter)
        if login:
            params["login"] = login
        return self.client._get("api/notifications/list", params=params)

    def remove_notification(self, login=None, type=None, channel=None, project=None):
        """
        Remove a notification.
        :param login: User login
        :param type: Notification type
        :param channel: Channel
        :param project: Project key
        """
        if type is None:
            raise TypeError("notification type is required")
        params = web_params(login=login, type=type)
        if channel:
            params["channel"] = channel
        if project:
            params["project"] = project
        return self.client._post("api/notifications/remove", params=params)
