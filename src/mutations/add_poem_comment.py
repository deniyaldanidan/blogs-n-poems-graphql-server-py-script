from requests import Session
from decorators.login_dec import login_dec
from decorators.success_obj_logger_dec import success_obj_logger_dec
from helpers.api_urls import API_URLS
from helpers.get_success_obj import get_success_obj
from helpers.custom_errors import OperationFailedError

MUTATION = """
mutation addPoemComnt($data:CommentInput!){
    addPoemComment(data:$data){
        success
        message
    }
}
"""


@login_dec
@success_obj_logger_dec
def add_poem_comment(user, comment_input):
    s: Session = user["session"]
    req = s.post(
        API_URLS.graphql, json={"query": MUTATION, "variables": {"data": comment_input}}
    )
    res = req.json()
    if req.ok:
        return get_success_obj(
            username=user["username"], message=res["data"]["addPoemComment"]["message"]
        )
    print(res)
    raise OperationFailedError(
        f"{user["username"]} : add_poem_comment for poem-id {comment_input["id"]} failed"
    )
