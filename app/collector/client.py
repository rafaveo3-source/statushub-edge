from app.core.http import HttpClient
from app.core.config import settings


class StatusHubClient:

    def __init__(self):

        self.http = HttpClient()

        self.base_url = settings.BASE_URL

    def get(self, endpoint, **kwargs):

        url = self.base_url + endpoint

        return self.http.get(url, **kwargs)