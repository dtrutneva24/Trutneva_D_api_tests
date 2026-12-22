import uuid
from api.base_api import BaseApi


class AuthApi(BaseApi):
    REGISTER = "/api/register"
    LOGIN = "/api/login"

    @staticmethod
    def _credentials():
        uid = uuid.uuid4().hex[:10]
        return {
            "email": f"user_{uid}@mail.com",
            "password": "Password123",
            "username": f"user_{uid}",
        }

    def register(self, email=None, password=None, username=None):
        creds = self._credentials()
        payload = {
            "email": email or creds["email"],
            "password": password or creds["password"],
            "username": username or creds["username"],
        }
        response = self.post(self.REGISTER, json=payload)
        return response, payload

    def login(self, email, password):
        return self.post(self.LOGIN, json={"email": email, "password": password})

    def get_token(self):
        _, creds = self.register()
        resp = self.login(creds["email"], creds["password"])
        return resp.json()["token"]
