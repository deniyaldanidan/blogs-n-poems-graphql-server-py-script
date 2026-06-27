"""Module for Custom Exceptions"""


class AuthenticationFailedError(Exception):
    """
    Raised when authentication fails
    """

    def __init__(self, *args):
        super().__init__(*args)


class NotFoundError(Exception):
    """Raised when requested resource not found"""

    def __init__(self, *args):
        super().__init__(*args)


class UserDoesnotExistError(Exception):
    """Raised when requested user does not exist in the User-Credentials DICT"""

    def __init__(self, *args):
        super().__init__(*args)


class OperationFailedError(Exception):
    """Raised when currently running operation fails"""

    def __init__(self, *args):
        super().__init__(*args)
