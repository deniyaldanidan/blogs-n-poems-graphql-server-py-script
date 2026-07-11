import concurrent.futures as cfutures
import json
import time
from pathlib import Path
from helpers.get_user import get_user
from helpers.custom_errors import NotFoundError
from helpers.user_credentials import ADMIN_NAME
from mutations.accept_deny_poet_blogger_request import accept_deny_poet_blogger_request
from queries.get_all_admin_poet_blogger_requests import (
    get_all_admin_poet_blogger_requests,
)


def phase_1():
    POET_BLOGGER_REQS_PATH = "outputs/admin_poet_blogger_reqs.json"
    file_path = Path(POET_BLOGGER_REQS_PATH)
    if file_path.is_file() is not True:
        raise NotFoundError("outputs/admin_poet_blogger_reqs.json not found")
    with open(POET_BLOGGER_REQS_PATH, mode="r", encoding="utf-8") as reqs_data:
        reqs = json.load(reqs_data)
        with cfutures.ThreadPoolExecutor() as executor:
            for req in reqs:
                curr_user = get_user(req["requestedBy"]["name"])
                status = "accepted" if req["role"] in curr_user["role"] else "declined"
                executor.submit(
                    accept_deny_poet_blogger_request, ADMIN_NAME, int(req["id"]), status
                )
    print("Requested are accepted or declined, Sleeping for 5 seconds")
    time.sleep(5)
    get_all_admin_poet_blogger_requests(ADMIN_NAME)
    print("End of PHASE_1, Sleeping for 3 seconds")
    time.sleep(3)
