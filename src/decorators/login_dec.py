from helpers.get_user import get_user
from auth.user_login import login


def login_dec(base_fn):
    """REMEMBER: first param should be user=name of the user"""

    def wrapper(*args, **kwargs):
        user = ""
        if len(args) > 0:
            args = list(args)
            user = args[0]
        if "user" in kwargs:
            user = kwargs["user"]
        user = get_user(user)
        s = login(
            username=user["username"],
            password=user["password"],
            name=user["name"],
            email=user["email"],
        )
        user["session"] = s
        if len(args) > 0:
            args[0] = user
        if "user" in kwargs:
            kwargs["user"] = user
        return base_fn(*args, **kwargs)

    return wrapper
