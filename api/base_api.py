import requests


class BaseApi:
    BASE_URL = "http://185.240.103.201:8000"

    def _headers(self):
        return {"accept": "application/json"}

    def get(self, endpoint, item_id=None, **kwargs):
        url = f"{self.BASE_URL}{endpoint}"
        if item_id is not None:
            url = f"{url}/{item_id}"
        return requests.get(url, headers=self._headers(), **kwargs)

    def post(self, endpoint, json=None, **kwargs):
        return requests.post(
            f"{self.BASE_URL}{endpoint}",
            json=json,
            headers=self._headers(),
            **kwargs,
        )

    def delete(self, endpoint, item_id=None, **kwargs):
        url = f"{self.BASE_URL}{endpoint}"
        if item_id is not None:
            url = f"{url}/{item_id}"
        return requests.delete(url, headers=self._headers(), **kwargs)
