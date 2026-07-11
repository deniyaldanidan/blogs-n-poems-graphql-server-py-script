from typing import Literal
import concurrent.futures as cfutures
import json
import time
from random import randint
from mutations.change_correction_request_status import change_correction_request_status
from helpers.user_credentials import ADMIN_NAME, USER_CREDENTIALS
from queries.get_user_correction_reqs import get_user_correction_reqs
from queries.get_admin_correction_reqs import get_admin_correction_reqs
from queries.get_all_blogs_poems import get_all_blogs_poems


def generate_correction_status() -> Literal["corrected", "declined"]:
    return "corrected" if randint(1, 15) > 4 else "declined"


def phase_4():
    with open(
        "outputs/admin_correction_reqs.json", mode="r", encoding="utf-8"
    ) as corr_reqs_data:
        corr_reqs = json.load(corr_reqs_data)
        corr_reqs_ids = [int(x["id"]) for x in corr_reqs]
        with cfutures.ThreadPoolExecutor() as executor:
            for req_id in corr_reqs_ids:
                executor.submit(
                    change_correction_request_status,
                    ADMIN_NAME,
                    req_id,
                    generate_correction_status(),
                )
    print(
        "Correction request status are changed to corrected or declined, Sleeping for 4 seconds"
    )
    time.sleep(4)
    get_admin_correction_reqs(ADMIN_NAME)
    eligible_users = [
        x
        for x in USER_CREDENTIALS
        if "blogger" in USER_CREDENTIALS[x]["role"]
        or "poet" in USER_CREDENTIALS[x]["role"]
    ]
    with cfutures.ThreadPoolExecutor() as executor:
        executor.map(get_user_correction_reqs, eligible_users)
    # for user in eligible_users:
    # get_user_correction_reqs(user)

    get_all_blogs_poems()
    print("End of PHASE_4, Sleeping for 3 seconds")
    time.sleep(3)
