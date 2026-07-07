from requests import Session
from decorators.login_dec import login_dec
from decorators.success_obj_logger_dec import success_obj_logger_dec
from helpers.api_urls import API_URLS
from helpers.get_success_obj import get_success_obj
from helpers.custom_errors import OperationFailedError

mutation = """
mutation createPoem($data:PoemInput!){
    addPoem(data:$data)    
}
"""


@login_dec
@success_obj_logger_dec
def create_poem(user, inp_data):
    s: Session = user["session"]
    req = s.post(
        API_URLS.graphql, json={"query": mutation, "variables": {"data": inp_data}}
    )
    res = req.json()
    if req.ok:
        return get_success_obj(
            username=user["username"],
            message=f"poem id: {res["data"]["addPoem"]} created",
        )
    print(res)
    raise OperationFailedError(f"{user["username"]} : create_poem failed")
