"""Check if the name exists in the user_credentials dictionary &
returns the user-credentials if exist"""

from helpers.user_credentials import USER_CREDENTIALS
from helpers.custom_errors import UserDoesnotExistError


def get_user(name: str):
    """Check if the name exists in the user_credentials dictionary &
    returns the user-credentials if exist

    Args:
        name (str): name of the user

    Raises:
        UserDoesnotExistError: raised when user does not exist in the user-credential

    Returns:
        user_credentials (dict):
        {
            "username": string,
            "password": string,
            "name": string,
            "email": string,
            "about": string,
            "role": []
        }

    """
    if name not in USER_CREDENTIALS:
        raise UserDoesnotExistError("User Credential does not exist")
    # username, uname, password, email, about = (
    #     USER_CREDENTIALS[name]["username"],
    #     USER_CREDENTIALS[name]["name"],
    #     USER_CREDENTIALS[name]["password"],
    #     USER_CREDENTIALS[name]["email"],
    #     USER_CREDENTIALS[name]["about"],
    # )
    # return [
    #     {"username": username, "name": uname, "password": password, "email": email},
    #     about,
    # ]
    return USER_CREDENTIALS[name]
