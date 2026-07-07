from decorators.login_dec import login_dec
from decorators.success_obj_logger_dec import success_obj_logger_dec
from helpers.custom_errors import OperationFailedError
from helpers.get_success_obj import get_success_obj
from requests import Session
from helpers.api_urls import API_URLS

mutation = """
mutation createBlog($blogData:BlogInput!){
    addBlog(data: $blogData)
}

"""


@login_dec
@success_obj_logger_dec
def create_blog(user, inp_data):
    s: Session = user["session"]
    req = s.post(
        API_URLS.graphql, json={"query": mutation, "variables": {"blogData": inp_data}}
    )
    res = req.json()
    if req.ok:
        # print(res)
        return get_success_obj(
            username=user["username"],
            message=f"blog id: {res["data"]["addBlog"]} created",
        )
    # ${res["data"]["addBlog"]["ID"]}
    print(res)
    raise OperationFailedError(f"{user["username"]} : create_blog failed")
