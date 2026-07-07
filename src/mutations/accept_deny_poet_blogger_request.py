from helpers.api_urls import API_URLS
from helpers.custom_errors import OperationFailedError
from decorators.login_dec import login_dec
from decorators.success_obj_logger_dec import success_obj_logger_dec
from requests import Session
from helpers.get_success_obj import get_success_obj

mutation = """
mutation changePoetBloggerReqStatus($id:Int!, $status:AdminPoetBloggerReqStatus!){
    acceptDeclinePoetBloggerRequest(id:$id, status:$status){
        success
        message
    }
}

"""


@login_dec
@success_obj_logger_dec
def accept_deny_poet_blogger_request(user, req_id, status):
    variables = {"id": req_id, "status": status}
    s: Session = user["session"]
    req = s.post(API_URLS.graphql, json={"query": mutation, "variables": variables})
    res = req.json()
    if req.ok:
        return get_success_obj(
            username=user["username"],
            message=res["data"]["acceptDeclinePoetBloggerRequest"]["message"],
        )
    print(res)
    raise OperationFailedError(
        f"{user["username"]} : accept_deny_poet_blogger_request failed"
    )
