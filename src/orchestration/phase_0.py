import json
import time
from helpers.user_credentials import USER_CREDENTIALS, ADMIN_NAME
from mutations.update_user_about import update_user_about
from mutations.submit_blogger_request import submit_blogger_request
from mutations.submit_poet_request import submit_poet_request
from queries.view_user_info import view_user_info
from queries.get_all_admin_poet_blogger_requests import (
    get_all_admin_poet_blogger_requests,
)


def phase_0():
    # * Update User-Info
    for user in USER_CREDENTIALS:
        update_user_about(user)
    print("User About Sections are updated, Sleeping for 5 seconds")
    time.sleep(5)
    # * Query User-Info and save it to json
    for user in USER_CREDENTIALS:
        view_user_info(user)
    print("User info's are queried, Moving to blogger/poet request submissions")
    # * Make User's submit requests
    with open("inputs/blog-requests.json", encoding="utf-8", mode="r") as blg_req_dt:
        blg_rqs = json.load(blg_req_dt)
        for blg_req in blg_rqs:
            submit_blogger_request(blg_req["name"])
    with open("inputs/poet-requests.json", encoding="utf-8", mode="r") as poem_req_dt:
        poem_rqs = json.load(poem_req_dt)
        for poem_req in poem_rqs:
            submit_poet_request(poem_req["name"])
    print("Users are submitting their requests, Sleeping for 6 seconds")
    time.sleep(6)
    get_all_admin_poet_blogger_requests(ADMIN_NAME)
    print("End of Phase-0, Sleeping for 4 seconds")
    time.sleep(4)
