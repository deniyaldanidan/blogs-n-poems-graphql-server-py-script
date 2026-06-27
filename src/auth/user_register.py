"""Register New User"""

import requests
from helpers import api_urls, status_codes, custom_errors


def user_register(username: str, password: str, name: str, email: str) -> str:
    """Register's new User. I Build it to use it inside login() fn"""
    req = requests.post(
        api_urls.API_URLS.register,
        json={"username": username, "name": name, "email": email, "password": password},
        timeout=2,
    )
    if req.status_code == status_codes.STATUS_CODE["created"]:
        return req.json()["auth"]
    print(req.json())
    raise custom_errors.AuthenticationFailedError()
