from typing import NamedTuple  # , Callable


class URLSCHEMA(NamedTuple):
    """Just an Typing class for API_URLS object"""

    graphql: str
    login: str
    register: str


MAIN_URL = "http://localhost:3500"

API_URLS = URLSCHEMA(
    graphql=f"{MAIN_URL}/graphql",
    login=f"{MAIN_URL}/auth/sign-in",
    register=f"{MAIN_URL}/auth/sign-up",
)
