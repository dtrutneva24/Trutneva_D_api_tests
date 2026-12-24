import os
from api.base_api import BaseApi


class AuthApi(BaseApi):
    REGISTER = "/api/register"
    LOGIN = "/api/login"

    def register(self, email, password, username):
        payload = {
            "email": email,
            "password": password,
            "username": username,
        }
        return self.post(self.REGISTER, json=payload)

    def login(self, email, password):
        return self.post(self.LOGIN, json={"email": email, "password": password})

    def get_token(self, email=None, password=None):
        email = email or os.getenv("USER1_EMAIL")
        password = password or os.getenv("USER1_PASSWORD")
        resp = self.login(email, password)
        return resp.json()["token"]
