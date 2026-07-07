from requests import Session
from decorators.login_dec import login_dec
from decorators.success_obj_logger_dec import success_obj_logger_dec
from helpers.get_success_obj import get_success_obj
from helpers.custom_errors import OperationFailedError
from helpers.api_urls import API_URLS

MUTATION = """
mutation likePoemMutation($poemId:Int!){
    likePoem(poemId:$poemId){
        success
        message
    }
}
"""


@login_dec
@success_obj_logger_dec
def like_poem(user, poem_id):
    s: Session = user["session"]
    req = s.post(
        API_URLS.graphql, json={"query": MUTATION, "variables": {"poemId": poem_id}}
    )
    res = req.json()
    if req.ok:
        return get_success_obj(
            username=user["username"], message=res["data"]["likePoem"]["message"]
        )
    print(res)
    raise OperationFailedError(
        f"{user["username"]} : like_poem for poemId: {poem_id} failed"
    )
