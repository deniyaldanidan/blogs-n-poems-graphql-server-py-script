from decorators.login_dec import login_dec
from requests import Session
from helpers.api_urls import API_URLS
from helpers.custom_errors import OperationFailedError
from helpers.save_to_json import save_to_json

query = """
query{
    viewUserInfo{
        name
        username
        email
        joinedAt
        about
    }
}
"""


@login_dec
def view_user_info(user):
    s: Session = user["session"]
    req = s.post(API_URLS.graphql, json={"query": query})
    res = req.json()
    if req.ok:
        res_data = res["data"]["viewUserInfo"]
        # print(res_data)
        save_to_json(filename=f"{user["username"]}_view_user_info", data=res_data)
        return
    print(res)
    raise OperationFailedError("view_user_info failed")
