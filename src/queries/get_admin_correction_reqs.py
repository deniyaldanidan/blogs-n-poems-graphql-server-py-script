from decorators.login_dec import login_dec
from helpers.save_to_json import save_to_json
from helpers.api_urls import API_URLS
from requests import Session
from helpers.custom_errors import OperationFailedError

query = """
query {
    getCorrectionRequests{
        id
        correction
        contentId
        contentType
        user{
            name
            username
            joinedAt
            about
        }
        deadline
        updatedAt
        status
        correctionContent{
            title
            description
            content
            createdAt 
            updatedAt 
            archive
        }
    }
}
"""


@login_dec
def get_admin_correction_reqs(user):
    s: Session = user["session"]
    req = s.post(API_URLS.graphql, json={"query": query})
    res = req.json()
    if req.ok:
        save_to_json(
            filename="admin_correction_reqs", data=res["data"]["getCorrectionRequests"]
        )
        return
    print(res)
    raise OperationFailedError(
        f"{user["username"]} : get_admin_correction_reqs failed."
    )
