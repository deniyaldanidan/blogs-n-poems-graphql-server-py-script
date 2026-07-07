from requests import Session
from decorators.login_dec import login_dec
from helpers.api_urls import API_URLS
from helpers.custom_errors import OperationFailedError
from helpers.save_to_json import save_to_json

query = """
query{
    getPoetBloggerRequests{
        id
        sample
        requestedBy{
            name
            username
            joinedAt
            about
        }
        requestedDate
        status
        role
    }
}

"""


@login_dec
def get_all_admin_poet_blogger_requests(user):
    s: Session = user["session"]
    req = s.post(API_URLS.graphql, json={"query": query})
    res = req.json()
    if req.ok:
        save_to_json("admin_poet_blogger_reqs", res["data"]["getPoetBloggerRequests"])
        return
    print(res)
    raise OperationFailedError(
        f"{user["username"]} : get_all_admin_poet_blogger_requests failed"
    )
