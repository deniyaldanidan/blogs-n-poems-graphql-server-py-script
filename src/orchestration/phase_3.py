import concurrent.futures as cfutures
from datetime import datetime, timedelta, timezone
import time
from random import randint, sample
import json
from helpers.user_credentials import ADMIN_NAME, USER_CREDENTIALS
from mutations.admin_create_correction_requests import admin_create_correction_requests
from queries.get_admin_correction_reqs import get_admin_correction_reqs
from queries.get_user_correction_reqs import get_user_correction_reqs


def generate_random_deadline():
    current = (datetime.now()).replace(tzinfo=timezone.utc)
    target = current + timedelta(days=randint(3, 7), hours=randint(1, 12))
    target = int(target.timestamp() * 1000)
    return target


def phase_3():
    # * Blog Corrections
    with open("outputs/all_blogs.json", encoding="utf-8", mode="r") as all_blogs_data:
        all_blgs = json.load(all_blogs_data)
        blogs_id = [x["id"] for x in all_blgs]
        with open(
            "inputs/blog-correction.json", encoding="utf-8", mode="r"
        ) as blg_corrs_data:
            blog_corrs = json.load(blg_corrs_data)
            corr_blogs = sample(blogs_id, len(blog_corrs))
            with cfutures.ThreadPoolExecutor() as executor:
                for x, blg_id in enumerate(corr_blogs):
                    correction_data = {
                        "correction": blog_corrs[x],
                        "contentId": int(blg_id),
                        "contentType": "blog",
                        "deadline": generate_random_deadline(),
                    }
                    executor.submit(
                        admin_create_correction_requests, ADMIN_NAME, correction_data
                    )
    print("Blog Corrections have been made, Sleeping for 4 seconds")
    time.sleep(4)
    # * Poem Corrections
    with open("outputs/all_poems.json", encoding="utf-8", mode="r") as all_poems_data:
        all_poms = json.load(all_poems_data)
        poems_id = [x["id"] for x in all_poms]
        with open(
            "inputs/poem-correction.json", encoding="utf-8", mode="r"
        ) as poem_corr_data:
            poem_corrs = json.load(poem_corr_data)
            corr_poems_ids = sample(poems_id, len(poem_corrs))
            with cfutures.ThreadPoolExecutor() as executor:
                for x, poem_id in enumerate(corr_poems_ids):
                    correction_data = {
                        "correction": poem_corrs[x],
                        "contentId": int(poem_id),
                        "contentType": "poem",
                        "deadline": generate_random_deadline(),
                    }
                    executor.submit(
                        admin_create_correction_requests, ADMIN_NAME, correction_data
                    )
    print("Poem Corrections have been made, Sleeping for 4 seconds")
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
    print("End of PHASE_3, Sleeping for 3 seconds")
    time.sleep(3)
