"""User Login Module"""

from requests import Session
from auth.user_register import user_register
from helpers import api_urls
from helpers.status_codes import STATUS_CODE
from helpers.custom_errors import AuthenticationFailedError


def login(username: str, password: str, email: str, name: str):
    """Login User Function"""
    s = Session()
    req = s.post(
        api_urls.API_URLS.login,
        json={"unameOrEmail": username, "pwd": password},
        timeout=2,
    )
    if req.status_code == STATUS_CODE["success"]:
        auth_token = req.json()["auth"]
        s.headers.update({"Authorization": f"Bearer {auth_token}"})
        return s

    if req.status_code == STATUS_CODE["not-found"]:
        auth_token = user_register(
            username=username, password=password, email=email, name=name
        )
        # print(auth_token)
        s.headers.update({"Authorization": f"Bearer {auth_token}"})
        return s
    print(req.json())
    raise AuthenticationFailedError("Authentication failed!")
